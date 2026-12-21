"""Beat times of the episode's music, so drawings can land on the beat (Inside Out blueprints, Dec 20, 2026).

mix.py calls write(BUILD, music, SR) with the music bed (before it ducks under the voice) and saves
build/beats.json: {"bpm": 112.4, "beats": [0.41, 0.95, ...]} in timeline seconds. render.py hands each scene its
beats as C.beats (scene time), and engine.blueprint() lands one stroke per beat. Numpy only.
"""
import json
import os

import numpy as np


def onset_envelope(x, sr, hop=256, n=1024):
    """Spectral flux: how much new energy each frame brings (log magnitude, positive changes only)."""
    if len(x) < n * 2:
        return np.zeros(1, np.float32), sr / hop
    win = np.hanning(n).astype(np.float32)
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[::hop]
    mags = []
    for i in range(0, len(frames), 2048):   # in blocks, so a 10-minute mix stays small in memory
        mags.append(np.log1p(30.0 * np.abs(np.fft.rfft(frames[i:i + 2048] * win, axis=1))).astype(np.float32))
    mag = np.concatenate(mags)
    flux = np.maximum(0.0, np.diff(mag, axis=0)).sum(axis=1)
    flux = np.concatenate([[0.0], flux])
    flux -= np.convolve(flux, np.ones(16) / 16, mode='same')   # remove the slow trend, keep the hits
    flux = np.maximum(flux, 0.0)
    return (flux / (flux.max() + 1e-9)).astype(np.float32), sr / hop


def beats(x, sr, lo=70.0, hi=180.0):
    """(bpm, beat times in seconds) from a mono signal: tempo by autocorrelation, phase by the strongest grid,
    then each beat nudged to the nearest onset peak."""
    n_fft = 1024
    env, fps = onset_envelope(np.asarray(x, np.float32), sr, n=n_fft)
    if env.max() <= 0:
        return 0.0, []
    ac = np.correlate(env, env, mode='full')[len(env) - 1:]
    lags = np.arange(int(fps * 60 / hi), int(fps * 60 / lo) + 1)
    lags = lags[lags < len(ac)]
    if len(lags) == 0:
        return 0.0, []
    bpm_of = 60.0 * fps / lags
    prior = np.exp(-0.5 * (np.log2(bpm_of / 120.0) / 0.9) ** 2)   # prefer tempos near 120 bpm
    lag = int(lags[np.argmax(ac[lags] * prior)])
    head = env[:int(fps * 8)]   # phase from the first 8 s, before a rounded tempo can drift
    scores = [head[o::lag].sum() for o in range(lag)]
    off = int(np.argmax(scores))
    out, w, b = [], max(1, lag // 6), off
    while b < len(env):   # walk beat to beat, each one snapped to the nearest onset peak, so the grid never drifts
        a, z = max(0, b - w), min(len(env), b + w + 1)
        peak = a + int(np.argmax(env[a:z]))
        b = peak if env[peak] > 0.05 else b
        out.append(b / fps + 0.5 * n_fft / sr)   # frame centre
        b += lag
    return 60.0 * fps / lag, [round(t, 3) for t in out]


def write(build, music, sr):
    step = max(1, int(sr // 12000))   # 48 kHz -> 12 kHz is plenty for finding beats
    bpm, bt = beats(np.asarray(music, np.float32)[::step], sr / step)
    json.dump({'bpm': round(bpm, 1), 'beats': bt}, open(os.path.join(build, 'beats.json'), 'w'))
    print('beats.json: %.1f bpm, %d beats' % (bpm, len(bt)), flush=True)


def load(build):
    p = os.path.join(build, 'beats.json')
    try:
        return json.load(open(p)).get('beats', [])
    except (OSError, ValueError):
        return []


def beat_index(t, beat_list):
    """Number of beats that have occurred at or before time t."""
    if not beat_list:
        return int(max(0.0, t) * 2.0)
    lo, hi = 0, len(beat_list)
    while lo < hi:
        mid = (lo + hi) // 2
        if beat_list[mid] <= t:
            lo = mid + 1
        else:
            hi = mid
    return lo


def pulse(t, beat_list, decay=0.22):
    """Smooth 0..1 impulse that spikes on each music beat and decays exponentially."""
    if not beat_list:
        phase = (t * 2.0) % 1.0
        return float(np.exp(-phase / max(0.05, decay))) * 0.55
    idx = beat_index(t, beat_list) - 1
    if idx < 0:
        return 0.0
    dt = max(0.0, t - beat_list[idx])
    return float(np.exp(-dt / max(0.04, decay)))
