"""Render the episode's scenes to build/scenes_out/NN_<id>.mp4 (one file per scene, 1920x1080, 30 fps).

Usage:
  python engine/render.py EP                       # all scenes, 2 processes
  python engine/render.py EP --scenes dreamer,mars # only some scenes
  python engine/render.py EP --still dreamer:4.5,mars:10   # JPEG stills -> build/stills/
  python engine/render.py EP --still dreamer:4.5 --clean   # stills without captions/HUD (thumbnails)
  python engine/render.py EP --sheet               # 3 stills per scene + contact sheets -> build/sheets/
  python engine/render.py EP --autothumb           # export exact 25%/50%/75% auto-thumbnail frames -> build/check/

EP's scenes.py must define BUILDERS = {scene_id: builder}; builder(C) returns draw(c, t).
"""
import argparse
import os
import subprocess
import sys
import time

import numpy as np

from common import episode, timeline

ap = argparse.ArgumentParser()
ap.add_argument('ep')
ap.add_argument('--scenes', default='all')
ap.add_argument('--still', default=None, help='sid:time,sid:time')
ap.add_argument('--clean', action='store_true', help='stills without captions, HUD and fact cards')
ap.add_argument('--sheet', action='store_true', help='contact sheets of 3 stills per scene')
ap.add_argument('--autothumb', action='store_true', help='export 25%/50%/75% auto-thumbnail payoff PNGs')
ap.add_argument('--jobs', type=int, default=2)
A = ap.parse_args()

EP, BUILD, S = episode(A.ep)
T = timeline(BUILD)
import engine  # noqa: E402
from engine import *  # noqa: E402,F401
from scenekit import Ctx  # noqa: E402
import scenekit  # noqa: E402
import beatsync  # noqa: E402
import sciencekit  # noqa: E402

scenekit.BEATS[:] = beatsync.load(BUILD)   # C.beats for every scene (empty until mix.py has run)
TOTAL_DUR = float(T.get('total') or (T['scenes'][-1]['end'] if T.get('scenes') else 0.0))
PAYOFF_MARKS = (TOTAL_DUR * 0.25, TOTAL_DUR * 0.50, TOTAL_DUR * 0.75) if TOTAL_DUR >= 20.0 else ()
scenekit.TOTAL_DUR = TOTAL_DUR
scenekit.PAYOFF_MARKS = PAYOFF_MARKS

import scenes  # noqa: E402  (the episode's scenes.py)

engine.HIGHLIGHT.update(S.get('highlight', []))
from common import CHANNEL  # noqa: E402
engine.YEL = CHANNEL.get('accent', engine.YEL)
TOTAL = len([s for s in T['scenes'] if s['level'] >= 1 and not s.get('close')])
SCENES = {s['id']: s for s in T['scenes']}
ORDER = [s['id'] for s in T['scenes']]
FACT_AT = {s['id']: s.get('fact_at') for s in S['scenes']}
FACT_AT.update({k: v for k, v in getattr(scenes, 'FACT_AT', {}).items() if FACT_AT.get(k) is None})
PAYOFF_SPEC = {s['id']: s.get('payoff_hook') for s in S['scenes']}
missing = [s for s in ORDER if s not in scenes.BUILDERS]
if missing:
    sys.exit('scenes.py has no builder for: %s' % ', '.join(missing))


def _payoff_strength(global_t):
    """Returns (strength 0..1, near_mark bool) for YouTube's 25%/50%/75% auto-thumbnail windows (+/-1.0s hold)."""
    if not PAYOFF_MARKS:
        return 0.0, False
    dist = min(abs(global_t - m) for m in PAYOFF_MARKS)
    near = dist <= 1.35
    if dist <= 0.65:
        return 1.0, True
    if dist <= 1.0:
        return 1.0 - ss(0.65, 1.0, dist), True
    return 0.0, near


def _payoff_headline(sc):
    custom = PAYOFF_SPEC.get(sc['id'])
    if custom:
        return str(custom)
    name = (sc.get('name') or '').strip()
    if name:
        words = name.split()
        return ' '.join(words[:4])
    return (S.get('thumb', {}).get('word') or S.get('topic', 'SCIENCE REVEAL'))


def build(sid):
    sc = SCENES[sid]
    C = Ctx(sc)
    draw = scenes.BUILDERS[sid](C)
    chunks = []
    for ln in sc['lines']:
        chunks += caption_chunks(ln)
    spans = []
    for i, (s0, e0, words) in enumerate(chunks):
        nxt = chunks[i + 1][0] if i + 1 < len(chunks) else e0 + 0.25
        end = nxt if nxt - e0 < 0.3 else e0 + 0.25
        spans.append((s0 - sc['start'], end - sc['start'], words))
    return sc, C, draw, spans


def frame(c, sc, C, draw, spans, t, clean=False):
    c.clear(skia.ColorBLACK)
    draw(c, t)
    if clean:
        return
    gt = sc['start'] + t
    p_str, near_payoff = _payoff_strength(gt)
    lvl = sc['level']
    if lvl >= 1 and not sc.get('close'):
        a = ss(1.15, 1.55, t) * (1 - ss(C.dur - 0.6, C.dur - 0.25, t)) * (1.0 - p_str)
        if a > 0.02:
            hud(c, lvl, sc['name'], a=a, t=t, label=sc.get('tag'), total=TOTAL)
        fi = FACT_AT.get(sc['id'])
        if fi is not None and sc.get('fact') and p_str < 0.25:
            t0 = C.L(fi) + 0.25
            end = C.L(fi + 1) - 0.45 if fi + 1 < len(C.ls) else C.dur - 0.6
            fact_card(c, t - t0, max(3.0, end - t0), sc['fact'])
        # Never draw dark chapter title slam cards near 25%/50%/75% auto-thumbnail marks
        if not near_payoff:
            level_slam(c, t, lvl, sc['name'], label=sc.get('tag'))

    if p_str > 0.02:
        badge = sc.get('tag') or 'INSIDE OUT'
        sciencekit.payoff_hero_overlay(c, _payoff_headline(sc), badge=badge, accent=engine.YEL, strength=p_str)
    else:
        for (s0, e0, words) in spans:
            if s0 <= t < e0:
                draw_caption(c, words, t - s0)
                break

    # Suppress black fades near 25%/50%/75% auto-thumbnail marks so YouTube never picks a dark transition
    if not near_payoff:
        fin = 1 - clamp(t / 0.2) if sc['id'] != ORDER[0] else 1 - clamp(t / 0.5)
        fout = ss(C.dur - 0.2, C.dur, t)
        k = max(fin, fout)
        if k > 0:
            fill(c, '#000000', k)


def surface():
    arr = np.zeros((H, W, 4), np.uint8)
    surf = skia.Surface(arr, colorType=skia.kRGBA_8888_ColorType)
    return arr, surf, surf.getCanvas()


def still(sid, t, clean=False, outdir=None, ext='jpg', out_path=None):
    import PIL.Image as I
    sc, C, draw, spans = build(sid)
    arr, surf, c = surface()
    t = min(max(0.0, t), max(0.0, C.dur - 0.05))
    frame(c, sc, C, draw, spans, t, clean)
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        fn = out_path
    else:
        outdir = outdir or os.path.join(BUILD, 'stills')
        os.makedirs(outdir, exist_ok=True)
        fn = os.path.join(outdir, '%s_%06.2f%s.%s' % (sid, t, '_clean' if clean else '', ext))
    im = I.fromarray(arr[:, :, :3].copy())
    if fn.lower().endswith('.png'):
        im.save(fn)
    else:
        im.save(fn, quality=90)
    return fn


def export_autothumbs():
    """Export exact 25%, 50%, and 75% frames to build/check/autothumb_{25,50,75}.png for visual verification."""
    outdir = os.path.join(BUILD, 'check')
    os.makedirs(outdir, exist_ok=True)
    out = []
    for pct, mark in ((25, TOTAL_DUR * 0.25), (50, TOTAL_DUR * 0.50), (75, TOTAL_DUR * 0.75)):
        target_sc = T['scenes'][-1]
        for sc in T['scenes']:
            if sc['start'] <= mark < sc['end']:
                target_sc = sc
                break
        local_t = max(0.0, mark - target_sc['start'])
        fn = os.path.join(outdir, 'autothumb_%d.png' % pct)
        still(target_sc['id'], local_t, clean=False, out_path=fn)
        out.append(fn)
    print('\n'.join(out))
    return out


def render_scene(sid):
    sc, C, draw, spans = build(sid)
    arr, surf, c = surface()
    outdir = os.path.join(BUILD, 'scenes_out')
    os.makedirs(outdir, exist_ok=True)
    n = int(round(C.dur * FPS))
    idx = ORDER.index(sid)
    tmp = os.path.join(outdir, '%02d_%s.tmp.mp4' % (idx, sid))
    out = os.path.join(outdir, '%02d_%s.mp4' % (idx, sid))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H),
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
           '-r', str(FPS), '-threads', '1', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(n):
        frame(c, sc, C, draw, spans, f / FPS)
        p.stdin.write(arr.tobytes())
    p.stdin.close()
    rc = p.wait()
    if rc == 0:
        os.replace(tmp, out)
    print('%s: %d frames in %.0fs rc=%d' % (sid, n, time.time() - t0, rc), flush=True)
    return rc


def sheets():
    """3 stills per scene (early / middle / late, captions on), 6 stills per sheet."""
    import PIL.Image as I
    import PIL.ImageDraw as D
    outdir = os.path.join(BUILD, 'sheets')
    os.makedirs(outdir, exist_ok=True)
    files = []
    for sid in ORDER:
        C = Ctx(SCENES[sid])
        ts = [C.L(min(1, len(C.ls) - 1)) + 0.6, C.dur * 0.55, C.L(len(C.ls) - 1) + (C.ld[-1] if C.ld else 0.5) * 0.6]
        for t in ts:
            files.append(still(sid, t, outdir=os.path.join(BUILD, 'stills')))
    out = []
    for k in range(0, len(files), 6):
        group = files[k:k + 6]
        w, h = 960, 540
        sheet = I.new('RGB', (2 * w, 3 * h), 'black')
        d = D.Draw(sheet)
        for i, f in enumerate(group):
            im = I.open(f).resize((w, h))
            sheet.paste(im, ((i % 2) * w, (i // 2) * h))
            d.rectangle([(i % 2) * w, (i // 2) * h, (i % 2) * w + 420, (i // 2) * h + 30], fill='black')
            d.text(((i % 2) * w + 8, (i // 2) * h + 8), os.path.basename(f), fill='yellow')
        fn = os.path.join(outdir, 'sheet_%02d.jpg' % (k // 6 + 1))
        sheet.save(fn, quality=82)
        out.append(fn)
    print('\n'.join(out))


if __name__ == '__main__':
    if A.autothumb:
        export_autothumbs()
        sys.exit(0)
    if A.still:
        for item in A.still.split(','):
            sid, tt = item.split(':')
            print(still(sid, float(tt), A.clean))
        sys.exit(0)
    if A.sheet:
        sheets()
        sys.exit(0)
    sids = ORDER if A.scenes == 'all' else A.scenes.split(',')
    from multiprocessing import Pool
    with Pool(A.jobs) as pool:
        rcs = pool.map(render_scene, sids, chunksize=1)
    if any(rcs):
        sys.exit('Some scenes failed: %s' % [s for s, r in zip(sids, rcs) if r])
