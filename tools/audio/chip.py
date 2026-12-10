"""MIDI 앞부분(최대 10초)을 8비트(사각파+삼각파)로 렌더링해 WAV로 저장한다."""
import sys, numpy as np, mido, wave
import mido.midifiles.meta as _mm
for _k in range(-7, 8):
    _mm._key_signature_decode.setdefault((_k, 255), 'C')
    _mm._key_signature_decode.setdefault((_k, 0), _mm._key_signature_decode.get((_k, 0), 'C'))
    _mm._key_signature_decode.setdefault((_k, 1), _mm._key_signature_decode.get((_k, 1), 'Am'))

SR = 32000
MAXLEN = 10.0

def load_notes(path):
    m = mido.MidiFile(path, clip=True)
    notes, on = [], {}
    # 템포 맵을 직접 적용
    tempo = 500000
    t = 0.0
    for msg in mido.merge_tracks(m.tracks):
        t += mido.tick2second(msg.time, m.ticks_per_beat, tempo)
        if msg.type == 'set_tempo':
            tempo = msg.tempo
        elif msg.type == 'note_on' and msg.velocity > 0 and getattr(msg, 'channel', 0) != 9:
            on[(msg.channel, msg.note)] = (t, msg.velocity)
        elif msg.type in ('note_off', 'note_on') and getattr(msg, 'channel', 0) != 9:
            k = (msg.channel, msg.note)
            if k in on:
                s, v = on.pop(k)
                notes.append((s, max(t, s + 0.03), msg.note, v))
    for (ch, n), (s, v) in on.items():
        notes.append((s, s + 0.5, n, v))
    notes = [n for n in notes if n[2] < 108]
    notes.sort()
    return notes

def hz(n):
    return 440.0 * 2 ** ((n - 69) / 12)

def render(path, start=None, maxlen=MAXLEN):
    notes = load_notes(path)
    if not notes:
        raise SystemExit('no notes: ' + path)
    t0 = (min(n[0] for n in notes) if start is None else start)
    t0 = max(0, t0 - 0.03)
    win = [(max(0.0, s - t0), min(e, t0 + maxlen) - t0, p, v) for s, e, p, v in notes if s < t0 + maxlen and e > t0]
    total = min(maxlen, max(e for s, e, p, v in win) + 0.35)
    N = int(total * SR)
    out = np.zeros(N, dtype=np.float32)
    # 역할 배정: 시작 시점에 울리는 음 가운데 가장 높은 음=선율, 가장 낮은 음=베이스, 나머지 중 2개까지 화음
    for i, (s, e, p, v) in enumerate(win):
        act = [(p2) for (s2, e2, p2, v2) in win if s2 <= s + 1e-6 and e2 > s + 1e-6]
        act = sorted(set(act))
        if not act: continue
        rank_from_top = len([x for x in act if x > p])
        is_low = (p == act[0] and len(act) > 1 and act[-1] - p >= 9)
        if rank_from_top == 0:
            role = 'lead'
        elif is_low:
            role = 'bass'
        elif rank_from_top <= 2:
            role = 'harm'
        else:
            continue
        # 피아노·현악 등 아주 낮은 음은 한 옥타브 올려 스피커에서 들리게
        f = hz(p)
        if role != 'bass' and f < 110: f *= 2
        a0 = int(s * SR); a1 = min(N, int(e * SR))
        if a1 <= a0: continue
        tt = np.arange(a1 - a0) / SR
        ph = (f * tt) % 1.0
        if role == 'lead':
            w = np.where(ph < 0.5, 1.0, -1.0); amp = 0.30
        elif role == 'harm':
            w = np.where(ph < 0.25, 1.0, -1.0); amp = 0.14
        else:
            w = 4 * np.abs(ph - 0.5) - 1; amp = 0.30
        vel = 0.65 + 0.35 * (v / 127)
        dur = e - s
        env = np.ones_like(tt)
        att = min(int(0.004 * SR), len(tt) // 2); rel = min(len(tt) // 2, int(0.035 * SR))
        if att: env[:att] = np.linspace(0, 1, att, endpoint=False)
        if rel: env[-rel:] *= np.linspace(1, 0, rel)
        if role != 'bass' and dur > 0.5:
            env *= np.interp(tt, [0, dur], [1.0, 0.55])
        out[a0:a1] += (w * env * amp * vel).astype(np.float32)
    peak = np.max(np.abs(out)) or 1
    out *= 0.9 / peak
    fade = int(0.3 * SR)
    if fade < N: out[-fade:] *= np.linspace(1, 0, fade)
    return out, total, len(win)

def write_wav(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())

if __name__ == '__main__':
    x, total, n = render(sys.argv[1], float(sys.argv[3]) if len(sys.argv) > 3 else None)
    write_wav(sys.argv[2], x)
    print(round(total, 2), n)
