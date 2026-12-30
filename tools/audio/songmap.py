# 게임 곡 제목 -> MIDI(8비트로 변환). 없는 곡은 REC에 두고 실제 녹음을 쓴다.
M = '../../midi/'
MIDI = {
'그레고리오 성가': '0-medieval/gregorio/O_FILLI_ET_FILLAE.mid',
'성 요한 찬가 (Ut queant laxis)': '0-medieval/guido/ut_queant_laxis_commons.mid',
'오페라 〈오르페오〉 (1607년)': '1-renaissance/monteverdi/OTuChInnanziMorte.mid',
'바이올린 협주곡 〈사계〉': '2-baroque/vivaldi/nc-class-only/spring_mvt1.mid',
'오라토리오 〈메시아〉': '2-baroque/handel/handel-hallelujah.mid',
'〈수상 음악〉': '2-baroque/handel/cc-by/water_music_alla_hornpipe.mid',
'오페라 〈리날도〉 중 ‘울게 하소서’': '2-baroque/handel/lascia_chio_pianga.mid',
'마태 수난곡 (1727년)': '2-baroque/bach/O_Haupt_voll_Blut.mid',
'무반주 첼로 모음곡 (전 6곡)': '2-baroque/bach/bwv-1007-1.mid',
'G선상의 아리아': '2-baroque/bach/bach_air_bmv_1068.mid',
'바로크 오르간곡 ‘토카타와 푸가’ d단조': '2-baroque/bach/ToccataFugue.mid',
'골드베르크 변주곡': '2-baroque/bach/cc-by-sa/bwv-988-aria.mid',
'놀람 교향곡 (94번)': '3-classical/haydn/surprise_andante_bars1-8.mid',
'고별 교향곡 (45번)': '3-classical/haydn/nc-class-only/farewell_mvt1.mid',
'오라토리오 〈천지창조〉': '3-classical/haydn/cc-by/haydn-die-himmel-erzahlen-die-ehre-gottes.mid',
'트럼펫 협주곡 E♭장조 (1796년) 3악장': '3-classical/haydn/cc-by/trumpet_concerto_mvt3.mid',
'현악 4중주 〈황제〉': '3-classical/haydn/Austria.mid',
'피아노 소나타 11번 중 ‘터키 행진곡’': '3-classical/mozart/KV331_3_RondoAllaTurca.mid',
'오페라 〈피가로의 결혼〉': '3-classical/mozart/nc-class-only/figaro_overture_full.mid',
'오페라 〈마술피리〉': '3-classical/mozart/magicflute-14-koenigin-vocal.mid',
'교향곡 41번 〈주피터〉': '3-classical/mozart/nc-class-only/jupiter_mvt4_finale_full.mid',
'레퀴엠 d단조 (1791년 미완성) 중 ‘라크리모사’': '3-classical/mozart/lacrimosa_liszt_piano.mid',
'아이네 클라이네 나흐트무지크': '3-classical/mozart/eine-kleine-nachtmusik-mvt1.mid',
'피아노 소나타 8번 〈비창〉': '3-classical/beethoven/pathetique-3.mid',
'피아노 소나타 14번 〈월광〉': '3-classical/beethoven/moonlight-guitar-duo.mid',
'교향곡 3번 〈영웅〉': '3-classical/beethoven/nc-class-only/eroica_mvt1.mid',
'교향곡 5번 〈운명〉': '3-classical/beethoven/Symphony5_1.mid',
'교향곡 9번 〈합창〉': '3-classical/beethoven/ode.mid',
'엘리제를 위하여': '3-classical/beethoven/fur_Elise_WoO59.mid',
'가곡 〈마왕〉': '4-romantic/schubert/Erlkoenig.mid',
'가곡 〈송어〉': '4-romantic/schubert/forelle.mid',
'가곡 〈아베 마리아〉 (엘렌의 노래 3번)': '4-romantic/schubert/SchubertF-D839_AveMaria.mid',
'연가곡집 〈겨울 나그네〉': '4-romantic/schubert/winterreise/01_Gute_Nacht.mid',
'피아노 협주곡 1번 b단조 1악장': '4-romantic/tchaikovsky/piano_concerto1_main_theme.mid',
'발레 〈백조의 호수〉 중 ‘정경’': '4-romantic/tchaikovsky/nc-class-only/swan_lake_theme.mid',
'교향곡 6번 b단조 〈비창〉': '4-romantic/tchaikovsky/pathetique_I_theme2_bars0-1.mid',
'발레 〈호두까기 인형〉 중 ‘꽃의 왈츠’': '4-romantic/tchaikovsky/nc-class-only/nutcracker_waltz_of_the_flowers.mid',
'바이올린 협주곡 D장조 Op.35 1악장': '4-romantic/tchaikovsky/nc-class-only/violin_concerto_op35_part_a.mid',
'에튀드 〈혁명〉': '4-romantic/chopin/op-10-12-wfi.mid',
'녹턴 2번 E♭장조 Op.9-2': '4-romantic/chopin/cc-by-sa/chopin_nocturne_op9_n2.mid',
'프렐류드 〈무덤가〉': '4-romantic/chopin/Chop-28-20.mid',
'에튀드 〈겨울바람〉': '4-romantic/chopin/nc-class-only/etude_op25_11_winter_wind.mid',
'에튀드 〈흑건〉': '4-romantic/chopin/chp-10-05.mid',
'오페라 〈라 트라비아타〉': '4-romantic/verdi/Traviata_02.mid',
'오페라 〈나부코〉': '4-romantic/verdi/nabucco_va_pensiero.mid',
'오페라 〈아이다〉': '4-romantic/verdi/nc-class-only/aida_triumphal_march.mid',
'피아노 연습곡 〈라 캄파넬라〉': '4-romantic/liszt/nc-class-only/la_campanella_bitmidi_a.mid',
'피아노곡 〈헝가리 광시곡〉 2번': '4-romantic/liszt/cc-by/hungarian_rhapsody_2.mid',
'피아노곡 〈사랑의 꿈〉 3번': '4-romantic/liszt/cc-by-sa/liebestraum_3.mid',
'초절기교 연습곡 4번 〈마제파〉': '4-romantic/liszt/nc-class-only/transcendental_mazeppa.mid',
'교향곡 2번 〈부활〉 5악장': '4-romantic/mahler/cc-by-sa/mahler2_finale_chorale_bars1-6.mid',
'교향곡 5번 4악장 ‘아다지에토’': '4-romantic/mahler/cc-by-sa/mahler5_adagietto_theme_bars3-7.mid',
'악극 〈발퀴레〉': '4-romantic/wagner/nc-class-only/ride_of_the_valkyries.mid',
'악극 〈지크프리트〉': '4-romantic/wagner/siegfried_leitmotif.mid',
'피아노 연탄곡 〈헝가리 무곡〉 5번': '4-romantic/brahms/nc-class-only/hungarian_dance_5_full.mid',
'가곡 〈자장가〉 (Op.49-4)': '4-romantic/brahms/wiegenlied_op49_4.mid',
}
# 곡별 시작 위치(초). 지정이 없으면 첫 음부터.
START = {'에튀드 〈겨울바람〉': 19.9}

# 곡별 재생 속도 배율(느린 곡을 앞 10초 안에 더 많이 들려주려고 올린다)
SOFT = {'가곡 〈자장가〉 (Op.49-4)'}
HOLD = {'바로크 오르간곡 ‘토카타와 푸가’ d단조': 0.9}
# 10초보다 길게 담는 곡
LEN = {'G선상의 아리아': 11.8}
SPEED = {'G선상의 아리아': 0.85, '오페라 〈라 트라비아타〉': 1.6, '오페라 〈마술피리〉': 1.3, '피아노 소나타 11번 중 ‘터키 행진곡’': 1.3, '바로크 오르간곡 ‘토카타와 푸가’ d단조': 0.55, '성 요한 찬가 (Ut queant laxis)': 1.5, '마태 수난곡 (1727년)': 1.7}
