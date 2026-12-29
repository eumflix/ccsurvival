import os, subprocess, json, sys
from songmap import MIDI, START, M, SPEED, LEN, HOLD, SOFT
import chip
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
names = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
info = {}
for i, (title, rel) in enumerate(MIDI.items()):
    p = M + rel
    try:
        x, total, n = chip.render(p, START.get(title), maxlen=LEN.get(title, chip.MAXLEN), speed=SPEED.get(title, 1.0), hold=HOLD.get(title, 0.0), soft=title in SOFT)
    except SystemExit as e:
        print('FAIL', title, e); continue
    wav = f'{OUT}/m{i:02d}.wav'; mp3 = f'{OUT}/m{i:02d}.mp3'
    chip.write_wav(wav, x)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',wav,'-ac','1','-ar','32000','-b:a','56k',mp3],check=True)
    os.remove(wav)
    # 선율(최고음) 앞부분 확인용
    notes = chip.load_notes(p); t0 = min(a[0] for a in notes)
    lead = []
    for s,e,pp,v in notes:
        if s >= t0 and s < t0 + 10:
            if not lead or abs(s - lead[-1][0]) > 0.02: lead.append([s,pp])
            elif pp > lead[-1][1]: lead[-1][1] = pp
    seq = ' '.join(names[a[1]%12]+str(a[1]//12-1) for a in lead[:12])
    info[title] = dict(file=f'm{i:02d}.mp3', dur=round(total,2), notes=n, size=os.path.getsize(mp3))
    print(f'{title[:22]:24} {total:5.1f}s {n:4d}n {os.path.getsize(mp3)//1024:3d}KB  {seq}')
json.dump(info, open(f'{OUT}/info8.json','w'), ensure_ascii=False)
print('total KB', sum(v['size'] for v in info.values())//1024)
