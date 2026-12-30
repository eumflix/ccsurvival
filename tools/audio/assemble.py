"""렌더링한 8비트 음원·녹음을 audio/에 복사하고 게임에 넣을 목록(JS)과 AUDIO_CREDITS.md를 만든다."""
import json, os, shutil, sys
from songmap import MIDI
aud8, rec, out = sys.argv[1], sys.argv[2], sys.argv[3]   # out = repo root
info = json.load(open(f'{aud8}/info8.json'))
REC = {  # 제목 -> (파일키, 출처 설명)
'G선상의 아리아': ('air', 'Bach, Air (BWV 1068) — United States Air Force Strings, Collage (2000), Public Domain'),
'무반주 첼로 모음곡 (전 6곡)': ('cello1', 'Bach, Cello Suite No. 1 Prelude — Lud and Schlatts Musical Emporium (Philip Milman), CC BY 3.0'),
'모테트 〈아베 마리아, 조용한 처녀〉': ('josquin', 'Josquin des Prez, Ave Maria… virgo serena (Bruno Turner) — Internet Archive'),
'교황 마르첼리 미사': ('marcelli', 'Palestrina, Missa Papae Marcelli (Tallis Scholars) — Internet Archive'),
'마드리갈 〈언덕 위를 거닐며〉': ('vestiva', 'Palestrina, Vestiva i colli (Regensburg) — Internet Archive'),
'협주곡 〈조화의 영감〉': ('estro', 'Vivaldi, L\'estro armonico — Internet Archive'),
'만돌린 협주곡 C장조': ('mandolin', 'Vivaldi, Mandolin Concerto RV 425 (Lagoya, Presti) — Internet Archive'),
'연가곡집 〈백조의 노래〉': ('schwanen', 'Schubert, Ständchen D.957 (Björling 1958) — Internet Archive'),
'오페라 〈리골레토〉': ('rigoletto', 'Verdi, La donna è mobile (Rigoletto Highlights, 1962 LP) — Internet Archive'),
'교향곡 1번 〈거인〉 4악장': ('giant', 'Mahler, Symphony 1, IV (Ozawa, BSO) — Internet Archive'),
'〈대지의 노래〉 중 ‘이별’': ('erde', 'Mahler, Der Abschied (Ludwig, Karajan) — Internet Archive'),
'악극 〈라인의 황금〉': ('rheingold', 'Wagner, Das Rheingold prelude (Karajan) — Internet Archive'),
'악극 〈신들의 황혼〉': ('gotter', 'Wagner, Siegfried's Funeral March (Furtwängler, 1950s LP) — Internet Archive'),
'오페라 〈방황하는 네덜란드인〉': ('dutchman', 'Wagner, Flying Dutchman Overture (Library of Congress jukebox) — Internet Archive, Public Domain Mark'),
'오페라 〈피가로의 결혼〉': ('figaro', 'Mozart, Le nozze di Figaro: Non più andrai (van Dam, Marriner) — Internet Archive'),
'레퀴엠 d단조 (1791년 미완성) 중 ‘라크리모사’': ('lacrimosa', 'Mozart, Requiem, Lacrimosa (Fritz Münch, Strasbourg 1928) — Internet Archive'),
'오페라 〈마술피리〉': ('queen', 'Mozart, Der Hölle Rache (Irene Eden, 78rpm) — Internet Archive, Public Domain Mark'),
'그레고리오 성가': ('gregorian', 'Gregorian Chant Mass — Internet Archive, Public Domain'),
'성 요한 찬가 (Ut queant laxis)': ('johannes', 'Himno a San Juan Bautista (Johannes. Hymnus) — Internet Archive, Public Domain Mark'),
'오페라 〈오르페오〉 (1607년)': ('orfeo', 'Monteverdi, L'Orfeo Toccata (LP) — Internet Archive'),
'샹송 〈돈이 없으면〉': ('faulte', 'Josquin, Faulte d'argent (Pro Musica Antiqua, Safford) — Internet Archive'),
'바로크 오르간곡 ‘토카타와 푸가’ d단조': ('toccata', 'Bach, Toccata und Fuge d-Moll BWV 565 (Helmut Walcha, 1947) — Internet Archive'),
'〈독일 레퀴엠〉 (독일어 성경 가사)': ('requiem', 'Brahms, Ein deutsches Requiem, IV. Wie lieblich sind deine Wohnungen (RETN) — Internet Archive, CC BY-NC-ND 3.0'),
'교향곡 1번 c단조 (1876년 초연)': ('brahms1', 'Brahms, Symphony 1, I — Internet Archive, CC BY-NC-SA 3.0'),
'바이올린 협주곡 D장조 Op.77': ('brahmsvc', 'Brahms, Violin Concerto, I (Heifetz) — Internet Archive, CC BY-NC-SA 3.0'),
}
os.makedirs(f'{out}/audio', exist_ok=True)
man, lines = {}, []
for i, (title, rel) in enumerate(MIDI.items()):
    if title not in info or title in REC: continue
    n = f's{i:02d}.mp3'
    shutil.copy(f'{aud8}/{info[title]["file"]}', f'{out}/audio/{n}')
    lic = 'cc-by-sa' if '/cc-by-sa/' in rel else 'cc-by' if '/cc-by/' in rel else 'nc' if '/nc-class-only/' in rel else 'pd'
    man[title] = dict(k='m', d=info[title]['dur'], f=n, l=lic)
    lines.append(f'| {title} | 8비트 | `{rel}` | {dict(pd="PD/CC0", nc="미표기·수업용", **{"cc-by":"CC BY","cc-by-sa":"CC BY-SA"})[lic]} |')
for title, (key, src) in REC.items():
    p = f'{rec}/{key}.mp3'
    if not os.path.exists(p): continue
    n = f'r_{key}.mp3'
    shutil.copy(p, f'{out}/audio/{n}')
    man[title] = dict(k='r', d=10, f=n, l='rec')
    lines.append(f'| {title} | 실제 녹음 | {src} | 위 출처 참조 |')
json.dump(man, open(f'{out}/tools/audio/manifest.json', 'w'), ensure_ascii=False, indent=0)
open(f'{out}/AUDIO_CREDITS.md', 'w').write(
'# 게임 음원 목록과 출처\n\n폐쇄적인 수업용으로만 사용합니다. 공개 배포하지 마세요.\n\n'
'- 8비트: 저장소의 MIDI(`midi/`)에서 앞부분(최대 10초)을 사각파·삼각파로 변환한 것(`tools/audio/chip.py`). 원본 MIDI의 라이선스·제작자는 `MIDI_SOURCES.md` 참조.\n'
'- 실제 녹음: Internet Archive에 올라온 녹음의 앞 10초. 각 항목의 소장 페이지에서 권리 상태를 확인할 수 있습니다.\n'
'- CC BY / CC BY-SA 곡은 제작자 표기가 필요합니다(`MIDI_SOURCES.md`).\n\n'
'| 게임 곡 | 방식 | 원본 | 라이선스 |\n|---|---|---|---|\n' + '\n'.join(lines) + '\n')
print(len(man), 'songs;', sum(1 for v in man.values() if v['k'] == 'r'), 'recordings')
