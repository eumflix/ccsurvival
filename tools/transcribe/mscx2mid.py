"""Minimal MuseScore 4 (.mscz/.mscx) -> MIDI converter (notes, rests, ties, tuplets, tempo). No repeats unrolled.
usage: mscx2mid.py in.mscz out.mid"""
import sys, zipfile, io, xml.etree.ElementTree as ET
import mido
DUR = {'whole':1920,'half':960,'quarter':480,'eighth':240,'16th':120,'32nd':60,'64th':30,'128th':15,'256th':8,'breve':3840}
def load(p):
    if p.endswith('.mscz'):
        z = zipfile.ZipFile(p); n = [x for x in z.namelist() if x.endswith('.mscx')][0]; return ET.fromstring(z.read(n))
    return ET.parse(p).getroot()
def frac(s): a,b = s.split('/'); return int(a)*1920//int(b)
def dur_of(el, mlen):
    dt = el.findtext('durationType')
    if dt == 'measure': return mlen
    d = DUR[dt]; tot = d; add = d
    for _ in range(int(el.findtext('dots') or 0)): add //= 2; tot += add
    return tot
def convert(src, dst):
    root = load(src); sc = root.find('Score'); div = int(sc.findtext('Division') or 480); scale = div/480
    # staff -> program
    prog = {}
    for part in sc.findall('Part'):
        inst = part.find('Instrument'); iid = (inst.findtext('instrumentId') or '') if inst is not None else ''
        p = 52 if 'voice' in iid else 0
        for st in part.findall('Staff'): prog[st.get('id')] = p
    tempos = [(0, 120.0)]; tracks = {}; keyopen = {}
    for st in sc.findall('Staff'):
        sid = st.get('id'); ev = []; tick0 = 0; open_n = {}
        for ms in st.findall('Measure'):
            ts = ms.get('len'); mlen = frac(ts) if ts else None
            # find timesig to know length
            for v in ms.findall('voice'):
                for ch in v:
                    if ch.tag == 'TimeSig' and mlen is None:
                        mlen_ts = (int(ch.findtext('sigN')), int(ch.findtext('sigD'))); st_ts = mlen_ts
            if mlen is None: mlen = locals().get('st_ts') and st_ts[0]*1920//st_ts[1] or 1920
            longest = 0
            for v in ms.findall('voice'):
                t = tick0; stack = []
                def factor():
                    f = 1.0
                    for n, a in stack: f *= n/a
                    return f
                for el in v:
                    tg = el.tag
                    if tg == 'Tuplet': stack.append((int(el.findtext('normalNotes')), int(el.findtext('actualNotes'))))
                    elif tg == 'endTuplet':
                        if stack: stack.pop()
                    elif tg == 'location':
                        fr = el.findtext('fractions')
                        if fr: t += frac(fr)
                    elif tg == 'Tempo':
                        bps = float(el.findtext('tempo') or 2.0); tempos.append((t, bps*60))
                    elif tg == 'Rest':
                        t += int(dur_of(el, mlen)*factor())
                    elif tg == 'Chord':
                        if el.find('acciaccatura') is not None or el.find('appoggiatura') is not None or any(c.tag.startswith('grace') for c in el): continue
                        d = int(dur_of(el, mlen)*factor())
                        for n in el.findall('Note'):
                            if n.find('play') is not None and n.findtext('play') == '0': continue
                            p = int(n.findtext('pitch')); tie_next = tie_prev = False
                            for sp in n.findall('Spanner'):
                                if sp.get('type') == 'Tie':
                                    if sp.find('next') is not None: tie_next = True
                                    if sp.find('prev') is not None: tie_prev = True
                            if tie_prev and p in open_n:
                                ev_i = open_n[p]; ev[ev_i][1] = t + d - ev[ev_i][0]
                            else:
                                ev.append([t, d, p]); open_n[p] = len(ev)-1
                            if not tie_next: open_n.pop(p, None)
                        t += d
                longest = max(longest, t - tick0)
            tick0 += mlen
        tracks[sid] = ev
    mid = mido.MidiFile(ticks_per_beat=480)
    tr0 = mido.MidiTrack(); mid.tracks.append(tr0); last = 0
    tl = {}
    for t, bpm in tempos: tl[t] = bpm if (t not in tl or t != 0 or len(tempos) == 1 or bpm != 120.0 or True) else tl[t]
    if any(t == 0 and b != 120.0 for t, b in tempos): tl[0] = [b for t, b in tempos if t == 0 and b != 120.0][-1]
    for t, bpm in sorted(tl.items()):
        tr0.append(mido.MetaMessage('set_tempo', tempo=int(60e6/bpm), time=int(t) - last)); last = int(t)
    for k, (sid, ev) in enumerate(tracks.items()):
        ch = min(k, 8) if prog.get(sid) != 0 or True else 0
        tr = mido.MidiTrack(); mid.tracks.append(tr)
        tr.append(mido.Message('program_change', program=prog.get(sid, 0), channel=ch, time=0))
        msgs = []
        for t, d, p in ev: msgs += [(t, 1, p), (t+d, 0, p)]
        msgs.sort(key=lambda x: (x[0], x[1])); last = 0
        for t, on, p in msgs:
            tr.append(mido.Message('note_on' if on else 'note_off', note=p, velocity=80 if on else 0, channel=ch, time=int(t*scale) - last)); last = int(t*scale)
    mid.save(dst); return mid
if __name__ == '__main__':
    m = convert(sys.argv[1], sys.argv[2])
    n = sum(1 for t in m.tracks for x in t if x.type == 'note_on' and x.velocity > 0)
    print('sec=%.0f notes=%d' % (m.length, n))
