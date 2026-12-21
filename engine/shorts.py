"""Native 9:16 (1080x1920) Vertical Shorts Renderer -> build/short1.mp4 .. shortN.mp4

2026 Overhaul (modeled on Biscuit Says):
- Renders native full-bleed 9:16 vertical Skia frames directly from each chapter's 2D illustrated
  scene builder (or optional SHORT_BUILDERS[sid]), eliminating letterboxed 16:9 crops and static red CTAs.
- Target 18-35s standalone curiosity mystery per Short, cutting cleanly on sentence boundaries.
- 0.00s visual hook (no slow 2.3s dark title card blocking the opening frame).
- Bold 4-7 word muted hook header at top (clear of Shorts UI).
- Big word-by-word highlight captions (active spoken word pops in gold with scale bounce).
- Clean loop ending (fast 0.14s fade/loop, zero dead air).
- Preserves 100% of the output contract: build/short1.mp4..shortN.mp4, build/shorts.json, build/check/shortK.jpg.

Usage: python engine/shorts.py EP [--count N]
"""
import argparse
import json
import math
import os
import subprocess
import sys

import numpy as np

from common import CHANNEL, episode, run, short_title, timeline

ap = argparse.ArgumentParser()
ap.add_argument('ep')
ap.add_argument('--count', type=int, default=0, help='Override number of Shorts to render')
A = ap.parse_args()

EP, BUILD, S = episode(A.ep)
T = timeline(BUILD)

import skia  # noqa: E402
import engine as E  # noqa: E402
import scenekit  # noqa: E402
import beatsync  # noqa: E402

scenekit.BEATS[:] = beatsync.load(BUILD)
E.YEL = CHANNEL.get('accent', E.YEL)
E.HIGHLIGHT.update(S.get('highlight', []))

import scenes  # noqa: E402

audio_src = os.path.join(BUILD, 'mix.m4a')
if not os.path.exists(audio_src):
    audio_src = os.path.join(BUILD, 'final.mp4')
if not os.path.exists(audio_src):
    audio_src = os.path.join(BUILD, 'mix.wav')
if not os.path.exists(audio_src):
    sys.exit('Missing build/mix.m4a or build/final.mp4. Run mix.py / assemble.py first.')

VW, VH = 1080, 1920
FPS = 30
SHORT_MIN_S = 18.0
SHORT_MAX_S = 35.0

by_id = {s['id']: s for s in T['scenes']}
chap = [s for s in T['scenes'] if s['level'] >= 1 and not s.get('close')]
N = A.count if A.count > 0 else int(S.get('shorts_count') or 5)
long_enough = [s for s in chap if s['end'] - s['start'] >= SHORT_MIN_S]
if not long_enough:
    long_enough = chap
n = len(long_enough)
order = [n - 1, n * 2 // 3 - 1, n // 3 - 1, n * 5 // 6 - 1, n // 2 - 1] + list(range(n))
pick = []
for i in order:
    if 0 <= i < n and long_enough[i]['id'] not in pick:
        pick.append(long_enough[i]['id'])
pick = [sid for sid in (S.get('shorts') or pick) if sid in by_id]
topic = S.get('topic', '')
os.makedirs(os.path.join(BUILD, 'check'), exist_ok=True)
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def _hook_header_text(sc):
    """Build a crisp 4-7 word muted hook header for the top of the 9:16 Short."""
    custom = sc.get('short_hook') or sc.get('short_card')
    if custom:
        words = str(custom).strip().split()
        return ' '.join(words[:7])
    name = (sc.get('name') or '').strip()
    if len(name.split()) >= 4:
        return ' '.join(name.split()[:7])
    base = (S.get('short_kicker') or S.get('title') or topic).strip()
    words = base.split()
    return ' '.join(words[:7])


def _choose_window(sc):
    """Pick a tight 18-35s standalone curiosity arc from sc['lines'] ending on a clean sentence."""
    start = float(sc['start'])
    full_end = float(sc['end']) - 0.15
    if full_end - start <= SHORT_MAX_S:
        return start, max(start + 6.0, full_end)
    lines = sc.get('lines') or []
    best_end = start + SHORT_MAX_S
    candidates = []
    for ln in lines:
        e = float(ln['start']) + float(ln['dur']) + 0.35
        d = e - start
        if SHORT_MIN_S <= d <= SHORT_MAX_S:
            candidates.append(e)
    if candidates:
        best_end = candidates[-1]
    return start, min(full_end, best_end)


def _build_word_spans(sc, win_start, win_end):
    """Build word-by-word highlight caption chunks [(chunk_start, chunk_end, [(word, w_start, w_end), ...])]."""
    chunks = []
    for ln in sc.get('lines', []):
        ls = float(ln['start'])
        ld = max(0.25, float(ln['dur']))
        if ls + ld < win_start or ls > win_end:
            continue
        words = str(ln.get('cap') or ln.get('text') or '').split()
        if not words:
            continue
        # Distribute line duration across words proportional to character length (+2 for natural pause)
        weights = [max(2, len(w) + 1) for w in words]
        total_w = float(sum(weights))
        timed = []
        acc = 0.0
        for w, wt in zip(words, weights):
            ws = ls + (acc / total_w) * ld
            we = ls + ((acc + wt) / total_w) * ld
            timed.append((w, ws - win_start, we - win_start))
            acc += wt
        # Group into punchy 3-4 word vertical caption chunks
        cur = []
        for item in timed:
            cur.append(item)
            txt = ' '.join(x[0] for x in cur)
            if len(cur) >= 4 or len(txt) >= 20 or (item[0].endswith(('.', '?', '!')) and len(cur) >= 2):
                chunks.append((cur[0][1], cur[-1][2] + 0.14, cur))
                cur = []
        if cur:
            chunks.append((cur[0][1], cur[-1][2] + 0.16, cur))
    # Prevent overlaps
    for i in range(len(chunks) - 1):
        if chunks[i][1] > chunks[i + 1][0]:
            chunks[i] = (chunks[i][0], chunks[i + 1][0], chunks[i][2])
    return chunks


def _draw_hook_header(c, kicker, hook_text, t, accent):
    """Bold 4-7 word muted hook header at top of 9:16 frame (safe below status bar & clear of Shorts UI)."""
    pop = E.lerp(0.94, 1.0, E.eout(E.clamp(t / 0.18)))
    c.save()
    c.translate(VW / 2, 180)
    c.scale(pop, pop)
    # Subtle top gradient for crisp legibility
    # Small muted pill kicker
    kt = str(kicker or 'SCIENCE MYSTERY').upper()[:26]
    kw = E.tw(kt, 28, 'black') + 40
    E.rrect(c, -kw / 2, -96, kw / 2, -52, 22, E.P('#060C18', 0.78))
    E.rrect(c, -kw / 2, -96, kw / 2, -52, 22, E.P(accent, 0.85, stroke=2.5))
    E.text(c, kt, 0, -64, 28, 'black', accent)
    # Bold 4-7 word hook (1 or 2 lines max)
    ht = hook_text.upper()
    lines = E.wrap(ht, 62, VW - 130, 'anton')
    if len(lines) > 2:
        lines = E.wrap(ht, 52, VW - 130, 'anton')[:2]
        sz = 52
    else:
        sz = 62
    for idx, ln in enumerate(lines):
        E.text(c, ln, 0, 12 + idx * (sz + 10), sz, 'anton', '#FFFFFF', stroke=11, stroke_col='#040812', shadow=0.5)
    c.restore()


def _draw_word_captions(c, chunk_words, t, accent):
    """Biscuit-Says-style big word-by-word highlight captions at y=1445 (safely above Shorts bottom UI)."""
    size = 76
    space = E.tw(' ', size, 'anton') + 10 + 10
    # Auto-shrink slightly if chunk is wide
    while True:
        widths = [E.tw(w.upper(), size, 'anton') for (w, _, _) in chunk_words]
        total = sum(widths) + space * max(0, len(widths) - 1)
        if total <= VW - 120 or size <= 48:
            break
        size -= 4
        space = E.tw(' ', size, 'anton')

    y = 1455
    # Soft backing pill for rock-solid mobile legibility
    pad_x, pad_y = 32, 24
    E.rrect(c, VW / 2 - total / 2 - pad_x, y - size - pad_y + 10,
            VW / 2 + total / 2 + pad_x, y + pad_y + 6, 26, E.P('#040812', 0.56))

    x = VW / 2 - total / 2
    for (w, ws, we), wd in zip(chunk_words, widths):
        active = ws <= t <= we + 0.06
        is_key = any(ch.isdigit() for ch in w) or w.strip('.,!?:') in E.HIGHLIGHT
        col_w = '#FFD21F' if active else (accent if is_key else '#FFFFFF')
        sc_w = 1.13 if active else 1.0
        c.save()
        c.translate(x + wd / 2, y)
        c.scale(sc_w, sc_w)
        E.text(c, w.upper(), 0, 0, size, 'anton', col_w, stroke=14 if active else 11, stroke_col='#040812', shadow=0.45)
        c.restore()
        x += wd + space


def render_short(k, sid):
    sc = by_id[sid]
    C = scenekit.Ctx(sc)
    win_start, win_end = _choose_window(sc)
    dur = round(win_end - win_start, 2)
    n_frames = max(1, int(round(dur * FPS)))
    word_spans = _build_word_spans(sc, win_start, win_end)
    hook_txt = _hook_header_text(sc)
    kicker = sc.get('tag') or 'INSIDE OUT'

    short_builders = getattr(scenes, 'SHORT_BUILDERS', {})
    native_fn = short_builders.get(sid)(C) if sid in short_builders else None
    scene_fn = None if native_fn else scenes.BUILDERS[sid](C)

    # Reusable offscreen 16:9 canvas (clean, no 16:9 HUD/captions) + native 9:16 output buffer
    src_surf = skia.Surface(E.W, E.H) if scene_fn else None
    src_c = src_surf.getCanvas() if src_surf else None
    bg_small = skia.Surface(90, 160) if scene_fn else None
    bg_small_c = bg_small.getCanvas() if bg_small else None
    out_arr = np.zeros((VH, VW, 4), np.uint8)
    out_surf = skia.Surface(out_arr, colorType=skia.kRGBA_8888_ColorType)
    c = out_surf.getCanvas()

    tmp_v = os.path.join(BUILD, 'short%d.video.mp4' % k)
    out_mp4 = os.path.join(BUILD, 'short%d.mp4' % k)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (VW, VH),
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp_v]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    mid_frame_idx = min(n_frames - 1, int(round(min(dur * 0.45, 5.0) * FPS)))
    preview_arr = None

    for f in range(n_frames):
        t = f / FPS
        scene_t = (win_start - sc['start']) + t
        bp = C.beat_pulse(scene_t)
        c.clear(skia.ColorBLACK)

        if native_fn:
            native_fn(c, scene_t)
        else:
            src_c.clear(skia.ColorBLACK)
            scene_fn(src_c, scene_t)
            snap = src_surf.makeImageSnapshot()

            # 1) Full-bleed vertical ambient background (fast 90x160 bilinear downscale/upscale bokeh — zero black bars!)
            bg_src = skia.Rect(360, 0, 1560, 1080)
            bg_small_c.drawImageRect(snap, bg_src, skia.Rect(0, 0, 90, 160), SAMP)
            c.drawImageRect(bg_small.makeImageSnapshot(), skia.Rect(0, 0, 90, 160), skia.Rect(0, 0, VW, VH), SAMP)
            c.drawRect(skia.Rect(0, 0, VW, VH), E.P('#040915', 0.34))

            # 2) Crisp native-framed hero 2D illustration in the vertical sweet spot (full subject + callouts unclipped!)
            zoom = 1.02 + 0.025 * bp + 0.015 * math.sin(t * 0.9)
            pan_x = math.sin(t * 0.5) * 18.0
            crop_w = 1760.0 / zoom
            crop_h = 1060.0 / zoom
            cx = E.W * 0.5 + pan_x
            cy = E.H * 0.5
            hero_src = skia.Rect(
                max(0, cx - crop_w / 2), max(0, cy - crop_h / 2),
                min(E.W, cx + crop_w / 2), min(E.H, cy + crop_h / 2),
            )
            # Maintain clean natural proportions (1080 x 760) centered in the hero sweet spot
            hero_dst = skia.Rect(0, 410, VW, 1170)
            c.drawImageRect(snap, hero_src, hero_dst, SAMP)

            # Soft top/bottom feather blends so hero illustration melts seamlessly into the 9:16 canvas
            c.drawRect(skia.Rect(0, 395, VW, 475), E.P(shader=E.lin(0, 395, 0, 475, [('#040915', 0.72), ('#040915', 0.0)])))
            c.drawRect(skia.Rect(0, 1095, VW, 1185), E.P(shader=E.lin(0, 1095, 0, 1185, [('#040915', 0.0), ('#040915', 0.78)])))

        # Top & bottom readability gradients
        c.drawRect(skia.Rect(0, 0, VW, 300), E.P(shader=E.lin(0, 0, 0, 300, [('#040812', 0.80), ('#040812', 0.0)])))
        c.drawRect(skia.Rect(0, 1340, VW, VH), E.P(shader=E.lin(0, 1340, 0, VH, [('#040812', 0.0), ('#040812', 0.82)])))

        # Bold 4-7 word muted hook header (0.00s immediate hook!)
        _draw_hook_header(c, kicker, hook_txt, t, E.YEL)

        # Big word-by-word highlight captions
        for (cs, ce, cwords) in word_spans:
            if cs <= t < ce:
                _draw_word_captions(c, cwords, t, E.YEL)
                break

        # Subtle channel handle watermark in safe bottom-center zone
        E.text(c, CHANNEL['handle'], VW / 2, 1615, 32, 'bold', '#CBD5E1', a=0.72)

        # Ultra-clean loop micro-fade (0.14s) so Shorts loop seamlessly
        fade_a = max(1.0 - E.clamp(t / 0.14), E.ss(dur - 0.14, dur, t))
        if fade_a > 0.01:
            E.fill(c, '#040812', fade_a * 0.6)

        if f == mid_frame_idx:
            preview_arr = out_arr[:, :, :3].copy()

        proc.stdin.write(out_arr.tobytes())

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError('ffmpeg video encode failed for short%d (rc=%d)' % (k, rc))

    # Mux exact audio slice from mix.m4a / final.mp4
    run(['ffmpeg', '-y', '-loglevel', 'error',
         '-i', tmp_v,
         '-ss', '%.3f' % win_start, '-t', '%.3f' % dur, '-i', audio_src,
         '-map', '0:v:0', '-map', '1:a:0',
         '-c:v', 'copy',
         '-af', 'afade=t=in:st=0:d=0.12,afade=t=out:st=%.2f:d=0.15' % max(0.1, dur - 0.15),
         '-c:a', 'aac', '-b:a', '128k', '-ar', '48000',
         '-shortest', '-movflags', '+faststart', out_mp4])
    if os.path.exists(tmp_v):
        os.remove(tmp_v)

    if preview_arr is not None:
        import PIL.Image as I
        im = I.fromarray(preview_arr)
        im.save(os.path.join(BUILD, 'check', 'short%d.png' % k))
        im.resize((540, 960)).save(os.path.join(BUILD, 'check', 'short%d.jpg' % k), quality=88)

    title = short_title(S.get('title', ''), sc.get('tag'), sc['name'])
    print(out_mp4, '%.1fs (native 9:16)' % dur, flush=True)
    return {
        'file': 'short%d.mp4' % k,
        'scene': sid,
        'level': sc['level'],
        'duration_s': dur,
        'title': title[:100],
        'description': '%s: %s. One part of "%s".' % ((sc.get('tag') or '').title(), sc['name'], S.get('title', '')),
        'tags': ['shorts', 'science', 'animals', 'explained', topic.lower()[:40]],
    }


shorts = [render_short(k, sid) for k, sid in enumerate(pick[:N], 1)]
json.dump(shorts, open(os.path.join(BUILD, 'shorts.json'), 'w'), indent=1, ensure_ascii=False)
print('Native 9:16 Shorts ready: build/check/short1.jpg .. short%d.jpg' % len(shorts))
