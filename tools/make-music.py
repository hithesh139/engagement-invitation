"""Make the soundtrack for video.html: a soft tune in raga Mohanam over a drone,
with temple bells on the scene changes. Writes tools/invite-music.wav (34 s).
Usage: python3 tools/make-music.py, then ffmpeg -i tools/invite-music.wav -c:a aac -b:a 128k invite-music.m4a"""
import wave, os
import numpy as np

SR = 44100
DUR = 34.0
N = int(SR * DUR)
out = np.zeros(N)
t_all = np.arange(N) / SR
SA = 293.66  # D
# Mohanam: Sa Ri Ga Pa Dha (and the upper octave)
SCALE = [1/2*3/2, 1/2*5/3, 1, 9/8, 5/4, 3/2, 5/3, 2, 9/4, 5/2]


def add(sig, at):
    i = int(at * SR)
    j = min(N, i + len(sig))
    out[i:j] += sig[: j - i]


def pluck(f, length=2.6, vol=0.22):
    t = np.arange(int(length * SR)) / SR
    s = np.zeros_like(t)
    for k, a in enumerate([1, .55, .33, .2, .12, .07], start=1):
        s += a * np.sin(2 * np.pi * f * k * (1 + .0007 * k) * t) * np.exp(-t * (1.6 + .9 * k))
    att = np.minimum(1, t / .008)
    return vol * s * att


def bell(f, length=6.0, vol=0.18):
    t = np.arange(int(length * SR)) / SR
    s = np.zeros_like(t)
    for r, a, d in [(1, 1, .7), (2.76, .5, 1.1), (5.4, .3, 1.8), (8.93, .15, 2.6), (.5, .25, .5)]:
        s += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d)
    return vol * s * np.minimum(1, t / .003)


# drone: Sa, Pa below, Sa below, gently breathing
env = np.minimum(1, t_all / 3) * np.minimum(1, (DUR - t_all) / 2.5)
breath = 1 + .15 * np.sin(2 * np.pi * t_all / 5.5)
for f, a in [(SA / 2, .06), (SA * 3 / 4, .035), (SA, .03), (SA * 2, .008)]:
    out += a * env * breath * (np.sin(2 * np.pi * f * t_all) + .3 * np.sin(4 * np.pi * f * t_all + .5))

# bells on the scene changes: opening, doors, rings, finale
for at, f in [(0.3, 880), (6.9, 660), (15.3, 1175), (27.9, 880), (29.6, 1175)]:
    add(bell(f), at)

# melody: phrases that walk the scale and settle on Sa or Pa
rng = np.random.default_rng(8)
beat = .42
t = 1.2
idx = 2
while t < 31.5:
    busy = 8 < t < 27
    n = rng.integers(5, 9) if busy else rng.integers(3, 6)
    for k in range(n):
        idx = int(np.clip(idx + rng.choice([-2, -1, -1, 1, 1, 2]), 0, len(SCALE) - 1))
        if k == n - 1:
            idx = min([2, 5, 7], key=lambda x: abs(x - idx))
        hold = 2 if (k == n - 1 or rng.random() < .2) else 1
        add(pluck(SA * SCALE[idx], vol=.2 if busy else .16), t)
        if busy and rng.random() < .3:
            add(pluck(SA * SCALE[max(0, idx - 2)], vol=.1), t + beat / 2)
        t += beat * hold
    t += beat * (1 if busy else 2)

# final cadence on Sa with Pa below, as the finale settles
add(pluck(SA, 4, .22), 31.8)
add(pluck(SA * 3 / 4, 4, .12), 31.8)
add(pluck(SA * 2, 4, .1), 32.3)

out *= np.minimum(1, (DUR - t_all) / 1.5)
# soft room: a few quiet echoes
rev = out.copy()
for d, g in [(.11, .25), (.23, .16), (.37, .1), (.53, .06)]:
    k = int(d * SR)
    rev[k:] += g * out[:-k]
rev /= np.abs(rev).max() / .8
pcm = (rev * 32767).astype(np.int16)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'invite-music.wav')
with wave.open(path, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('wrote', path)
