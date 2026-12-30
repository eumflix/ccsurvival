/**
 * 클래식 작곡가 서바이벌 - 랭킹 (구글 시트용 코드)
 * @OnlyCurrentDoc  ← 이 시트 하나만 읽고 쓰도록 권한을 좁히는 표시입니다. 지우지 마세요.
 *
 * [처음 한 번]
 *  1. 새 구글 시트 → 확장 프로그램 → Apps Script → 기본 코드를 지우고 이 코드 전체를 붙여 넣고 저장
 *  2. 위쪽 함수 목록에서 '처음설정'을 고르고 실행 → 권한 허용 → '랭킹'과 '금지어' 탭이 생김
 *  3. 배포 → 새 배포 → 유형 '웹 앱' → 실행: 나 / 액세스 권한: 모든 사용자 → 배포 → 웹 앱 URL 복사
 *
 * [관리]
 *  - 이상한 기록은 '숨김' 칸에 아무 글자나 적으면 순위에서 빠집니다(최대 1분 뒤 반영).
 *    줄을 지우면 같은 사람이 다시 올릴 수 있지만, 숨기면 다시 올려도 계속 숨겨집니다.
 *  - 막고 싶은 단어는 '금지어' 탭 A열에 한 줄에 하나씩 적습니다. 이미 올라온 별명에 들어 있으면 그것도 순위에서 빠집니다.
 *  - 코드를 고친 뒤에는 배포 → 배포 관리 → 연필 → 버전 '새 버전' → 배포 (주소가 그대로 유지됨)
 */

var TAB = '랭킹';
var HEAD = ['등록 시각', '난이도', '별명', '작곡가', '시대', '클리어', '시간(초)', '기기번호', '숨김'];
var DIFF = ['쉬움', '보통', '어려움', '불가능', '매우 어려움'];
var ERAS = ['중세', '르네상스', '바로크', '고전', '낭만'];
var ERA_OF = {
  '그레고리오 1세': 0, '귀도 다레초': 0, '조스캥 데 프레': 1, '팔레스트리나': 1, '몬테베르디': 1,
  '비발디': 2, '헨델': 2, '바흐': 2, '바로크의 몬테베르디': 2, '하이든': 3, '모차르트': 3, '베토벤': 3,
  '슈베르트': 4, '차이콥스키': 4, '쇼팽': 4, '베르디': 4, '리스트': 4, '말러': 4, '바그너': 4, '브람스': 4
};
var TOP = 20;          // 난이도별로 보여 줄 인원
var MAX_ROWS = 5000;   // 장난으로 시트가 넘치는 것을 막는 한도
var MIN_CLEAR = 130;   // 이보다 빠른 클리어는 게임 규칙상 불가능(마지막 단계만 120초)
var MAX_TIME = 7200;
var BAD_TAB = '금지어';  // 이 탭의 A열에 단어를 적으면 바로 막힌다(최대 1분 뒤 반영)
// 처음에 '금지어' 탭에 채워 넣는 기본 목록. 탭을 지워도 이 목록은 항상 적용된다
var BAD = ['시발', '씨발', '씨빨', '시빨', '쉬발', '씨바', '병신', '븅신', '빙신', '새끼', '쉐끼', '지랄', '존나', '좆', '좃', '엿먹',
  '섹스', '섹쓰', '야동', '보지', '자지', '느금', '니애미', '니애비', '엠창', '미친놈', '미친년', '개년', '썅', '쌍년', '쌍놈', '걸레', '창녀', '자살',
  '일베', '한남충', '김치녀', '틀딱', '급식충', '선생', '관리자', '운영자',
  'fuck', 'fuk', 'shit', 'sex', 'bitch', 'dick', 'porn', 'nigg', 'tlqkf', 'qudtls', 'whssk', 'admin'];

function 처음설정() {
  var sh = sheet_();
  badSheet_();
  SpreadsheetApp.getActiveSpreadsheet().setActiveSheet(sh);
}

/** 순위 읽기: {ok, top:{0:[…],1:[…],2:[…],3:[…],4:[…]}} */
function doGet() {
  try { return json_({ ok: true, top: top_() }); }
  catch (e) { return json_({ ok: false, err: 'server' }); }
}

/** 기록 올리기: 본문은 {name, diff, comp, won, t, id} 모양의 JSON 글자 */
function doPost(e) {
  var r;
  try { r = check_(JSON.parse(e.postData.contents)); }
  catch (x) { return json_({ ok: false, err: 'bad' }); }
  if (r.err) return json_({ ok: false, err: r.err });

  var cache = CacheService.getScriptCache();
  if (cache.get('w' + r.id)) return json_({ ok: false, err: 'wait' });

  var lock = LockService.getScriptLock();
  if (!lock.tryLock(10000)) return json_({ ok: false, err: 'busy' });
  try {
    cache.put('w' + r.id, '1', 5);
    var sh = sheet_(), rows = rows_(sh), at = -1;
    for (var i = 0; i < rows.length; i++) {
      if (rows[i].id === r.id && rows[i].diff === r.diff) { at = i; break; }
    }
    // 한 기기는 난이도마다 가장 좋은 기록 하나만 남긴다
    var better = at < 0 || order_(r, rows[at]) < 0;
    if (better) {
      if (at < 0 && rows.length >= MAX_ROWS) return json_({ ok: false, err: 'full' });
      var line = [new Date(), DIFF[r.diff], r.name, r.comp, ERAS[r.era], r.won ? 'O' : '', r.t, r.id];
      var n = at < 0 ? sh.getLastRow() + 1 : rows[at].row;
      if (n > sh.getMaxRows()) sh.insertRowsAfter(sh.getMaxRows(), 100);
      sh.getRange(n, 3, 1, 2).setNumberFormat('@');  // 별명이 숫자나 날짜로 바뀌지 않게
      sh.getRange(n, 8).setNumberFormat('@');
      sh.getRange(n, 1, 1, line.length).setValues([line]);  // '숨김' 칸은 건드리지 않는다
      SpreadsheetApp.flush();
      cache.remove('top');
    }
    // 내 순위(숨긴 기록이면 0)
    var words = badWords_();
    var list = rows_(sh).filter(function (x) { return x.diff === r.diff && !x.hide && !isBad_(x.name, words); }).sort(order_), rank = 0;
    for (var k = 0; k < list.length; k++) if (list[k].id === r.id) { rank = k + 1; break; }
    return json_({ ok: true, better: better, rank: rank, total: list.length, top: top_() });
  } catch (x) {
    return json_({ ok: false, err: 'server' });
  } finally {
    lock.releaseLock();
  }
}

/** 말이 안 되는 기록과 별명을 거른다 */
function check_(d) {
  var name = String(d.name || '').normalize('NFC').replace(/\s+/g, ' ').trim();
  if (!/^[가-힣A-Za-z0-9 ]{2,8}$/.test(name)) return { err: 'name' };
  if (/\d{4,}/.test(name.replace(/ /g, ''))) return { err: 'number' };  // 학번·전화번호로 보이는 숫자
  if (isBad_(name, badWords_())) return { err: 'word' };

  var diff = d.diff, t = Math.floor(Number(d.t)), comp = String(d.comp), won = d.won === true, id = String(d.id || '');
  if (!(diff in DIFF) || typeof diff !== 'number' || !Object.prototype.hasOwnProperty.call(ERA_OF, comp)) return { err: 'bad' };
  if (!(t >= 1 && t <= MAX_TIME) || (won && t < MIN_CLEAR)) return { err: 'bad' };
  if (!/^[a-z0-9]{12,40}$/.test(id)) return { err: 'bad' };
  return { name: name, diff: diff, comp: comp, era: ERA_OF[comp], won: won, t: t, id: id };
}

/** 띄어쓰기와 숫자를 끼워 넣거나(시1발) 글자를 늘려 써도(fuuuck) 찾아낸다 */
function squash_(w) { return String(w).normalize('NFC').toLowerCase().replace(/[^가-힣a-z]/g, ''); }
function isBad_(name, words) {
  var a = squash_(name), b = a.replace(/(.)\1+/g, '$1');
  return words.some(function (w) { return a.indexOf(w) >= 0 || b.indexOf(w) >= 0; });
}

/** 기본 목록 + '금지어' 탭. 한 글자짜리는 멀쩡한 별명까지 막으므로 무시한다(기본 목록은 예외) */
function badWords_() {
  var cache = CacheService.getScriptCache(), c = cache.get('bad');
  if (c) return JSON.parse(c);
  var sh = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(BAD_TAB), list = BAD.map(squash_);
  if (sh && sh.getLastRow() > 1) {
    sh.getRange(2, 1, sh.getLastRow() - 1, 1).getValues().forEach(function (v) {
      var w = squash_(v[0]);
      if (w.length >= 2 && list.indexOf(w) < 0) list.push(w);
    });
  }
  cache.put('bad', JSON.stringify(list), 60);
  return list;
}

function badSheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  if (ss.getSheetByName(BAD_TAB)) return;
  var sh = ss.insertSheet(BAD_TAB), rows = [['막을 단어 (한 줄에 하나, 두 글자 이상)']].concat(BAD.map(function (w) { return [w]; }));
  sh.getRange(1, 1, rows.length, 1).setValues(rows);
  sh.setFrozenRows(1);
}

/** 클리어 먼저 → 클리어끼리는 빠른 순 → 나머지는 시대가 높은 순, 오래 버틴 순 */
function order_(a, b) {
  if (a.won !== b.won) return a.won ? -1 : 1;
  if (a.won) return a.t - b.t;
  return (b.era - a.era) || (b.t - a.t);
}

/** 난이도별 상위 목록. 기기번호는 내보내지 않는다 */
function top_() {
  var cache = CacheService.getScriptCache(), c = cache.get('top');
  if (c) return JSON.parse(c);
  var words = badWords_(), out = {};
  var rows = rows_(sheet_()).filter(function (x) { return !isBad_(x.name, words); });
  for (var d = 0; d < DIFF.length; d++) {
    out[d] = rows.filter(function (x) { return x.diff === d && !x.hide; }).sort(order_).slice(0, TOP)
      .map(function (x) { return { name: x.name, comp: x.comp, era: x.era, won: x.won, t: x.t }; });
  }
  cache.put('top', JSON.stringify(out), 60);
  return out;
}

function rows_(sh) {
  var n = sh.getLastRow() - 1;
  if (n < 1) return [];
  return sh.getRange(2, 1, n, HEAD.length).getValues().map(function (v, i) {
    return { row: i + 2, diff: DIFF.indexOf(v[1]), name: String(v[2]), comp: String(v[3]), era: ERAS.indexOf(v[4]),
      won: v[5] === 'O', t: Number(v[6]), id: String(v[7]), hide: String(v[8]).trim() !== '' };
  }).filter(function (x) { return x.diff >= 0 && x.id; });
}

function sheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet(), sh = ss.getSheetByName(TAB);
  if (!sh) {
    sh = ss.insertSheet(TAB);
    sh.getRange(1, 1, 1, HEAD.length).setValues([HEAD]).setFontWeight('bold');
    sh.setFrozenRows(1);
  }
  return sh;
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
