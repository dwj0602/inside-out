"""Native 9:16 (1080x1920) Vertical Shorts Renderer -> build/short1.mp4 .. shortN.mp4

2026 View-Multiplier Upgrade:
- Full-bleed vertical 9:16 subject crop (or native SHORT_BUILDERS[sid]) filling the entire phone screen
  cleanly — eliminates small boxed 16:9 strips over blurred filler.
- Natural phrase-grouped kinetic captions strictly inside Google's vertical safe box
  (x: 48..888, y: 288..1248 on 1080x1920).
- Zero progress bar clutter; channel handle kept strictly clear of bottom Shorts UI (y <= 1500).
- Target 25-40s standalone curiosity mystery with a loopable visual/audio beat back to Frame 0.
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

VW, VH = 1080, 1920
FPS = 30
SHORT_MIN_S = 25.0
SHORT_MAX_S = 40.0

# Google/YouTube Shorts & Instagram Reels vertical mobile safe box (1080x1920)
SAFE_X_MIN = 48
SAFE_X_MAX = 888
SAFE_Y_MIN = 288
SAFE_Y_MAX = 1248
SAFE_W = SAFE_X_MAX - SAFE_X_MIN  # 840px
SAFE_CX = (SAFE_X_MIN + SAFE_X_MAX) / 2.0  # 468.0
HOOK_Y = 390
CAPTION_Y = 1140
HANDLE_Y = 1236  # strictly inside SAFE_Y_MAX (1248) and well above bottom UI zone (1500+)
LOOP_BLEND_S = 0.22

_CLAUSE_BREAKS = {'and', 'but', 'so', 'because', 'when', 'while', 'which', 'that', 'yet', 'then'}


def _hook_header_text(sc, S=None, topic=''):
    """Build a crisp 4-7 word muted hook header for the top of the 9:16 safe box."""
    custom = sc.get('short_hook') or sc.get('short_card')
    if custom:
        words = str(custom).strip().split()
        return ' '.join(words[:7])
    name = (sc.get('name') or '').strip()
    if len(name.split()) >= 4:
        return ' '.join(name.split()[:7])
    base = ((S or {}).get('short_kicker') or (S or {}).get('title') or topic).strip()
    words = base.split()
    return ' '.join(words[:7])


def _choose_window(sc):
    """Pick a tight 25-40s standalone curiosity arc from sc['lines'] ending on a clean sentence."""
    start = float(sc['start'])
    full_end = float(sc['end']) - 0.12
    if full_end - start <= SHORT_MAX_S:
        return start, max(start + 6.0, full_end)
    lines = sc.get('lines') or []
    best_end = start + SHORT_MAX_S
    candidates = []
    for ln in lines:
        e = float(ln['start']) + float(ln['dur']) + 0.30
        d = e - start
        if SHORT_MIN_S <= d <= SHORT_MAX_S:
            candidates.append(e)
    if candidates:
        best_end = candidates[-1]
    else:
        # Pick the closest clean sentence boundary <= SHORT_MAX_S
        under = [float(ln['start']) + float(ln['dur']) + 0.30 for ln in lines
                 if (float(ln['start']) + float(ln['dur']) + 0.30 - start) <= SHORT_MAX_S]
        if under:
            best_end = under[-1]
    return start, min(full_end, best_end)


def _group_natural_phrases(timed_words):
    """Group timed words [(word, ws, we), ...] into natural readable phrases (3-6 words, never 1-word orphans)."""
    groups = []
    cur = []
    n = len(timed_words)
    for idx, item in enumerate(timed_words):
        w = item[0]
        cur.append(item)
        txt = ' '.join(x[0] for x in cur)
        nxt_w = timed_words[idx + 1][0].lower().strip('.,!?;:') if idx + 1 < n else ''
        ends_punct = w.endswith(('.', '?', '!', ',', ';', ':', '—'))
        at_clause = nxt_w in _CLAUSE_BREAKS and len(cur) >= 3
        if (ends_punct and len(cur) >= 2) or at_clause or len(cur) >= 5 or len(txt) >= 26:
            groups.append(cur)
            cur = []
    if cur:
        # Avoid awkward 1-word orphan chunk by merging into previous phrase when reasonable
        if groups and len(cur) == 1 and len(groups[-1]) <= 5 and len(' '.join(x[0] for x in groups[-1] + cur)) <= 32:
            groups[-1].extend(cur)
        else:
            groups.append(cur)
    return groups


def _build_word_spans(sc, win_start, win_end):
    """Build natural phrase-grouped highlight caption chunks [(chunk_start, chunk_end, [(word, w_start, w_end), ...])]."""
    chunks = []
    for ln in sc.get('lines', []):
        ls = float(ln['start'])
        ld = max(0.25, float(ln['dur']))
        if ls + ld < win_start or ls > win_end:
            continue
        words = str(ln.get('cap') or ln.get('text') or '').split()
        if not words:
            continue
        weights = [max(2, len(w) + 1) for w in words]
        total_w = float(sum(weights))
        timed = []
        acc = 0.0
        for w, wt in zip(words, weights):
            ws = ls + (acc / total_w) * ld
            we = ls + ((acc + wt) / total_w) * ld
            timed.append((w, ws - win_start, we - win_start))
            acc += wt
        for grp in _group_natural_phrases(timed):
            chunks.append((grp[0][1], grp[-1][2] + 0.14, grp))
    for i in range(len(chunks) - 1):
        if chunks[i][1] > chunks[i + 1][0]:
            chunks[i] = (chunks[i][0], chunks[i + 1][0], chunks[i][2])
    return chunks


def _vertical_crop_rect(src_w, src_h, t, bp=0.0):
    """Compute a full-bleed 9:16 subject crop rect (x0, y0, x1, y1) from a 16:9 frame."""
    zoom = 1.04 + 0.025 * bp + 0.015 * math.sin(t * 0.85)
    crop_h = float(src_h) / zoom
    crop_w = crop_h * (float(VW) / float(VH))
    max_pan = max(0.0, (src_w - crop_w) * 0.12)
    pan_x = math.sin(t * 0.45) * min(38.0, max_pan)
    cx = src_w * 0.5 + pan_x
    cy = src_h * 0.5
    x0 = max(0.0, min(src_w - crop_w, cx - crop_w / 2.0))
    y0 = max(0.0, min(src_h - crop_h, cy - crop_h / 2.0))
    return (x0, y0, x0 + crop_w, y0 + crop_h)


# The 9:16 crop only ever shows the middle of the 16:9 scene: with zoom 1.04-1.08 and a pan of up to 38 px the
# source strip that is ALWAYS visible is about x 722..1198 (1920x1080). Scene widgets placed for the wide frame
# (depth_meter at x=1680, scale_bar at x=1180 w=560, callouts at 0.25 W / 0.72-0.75 W) were sliced by the crop
# edge, and visual QA rejected Shorts for "text on the right side is partially cut off by the frame edge".
# While a cropped Short is rendered, those helpers are wrapped so the widget is moved (and a scale bar narrowed)
# into that strip. The long-form render is untouched.
CROP_SAFE_L = 724.0
CROP_SAFE_R = 1196.0
_CROP_WIDGETS = ('depth_meter', 'pressure_gauge', 'scale_bar', 'callout')


def _shift_into_crop(x0, x1):
    """Horizontal shift that moves span [x0, x1] inside the always-visible crop strip (0 if already inside)."""
    span = CROP_SAFE_R - CROP_SAFE_L
    if x1 - x0 >= span or x0 < CROP_SAFE_L:
        return CROP_SAFE_L - x0
    if x1 > CROP_SAFE_R:
        return CROP_SAFE_R - x1
    return 0.0


def _install_crop_safe_widgets(scenes):
    """Wrap the scene's gauge/callout helpers; returns a restore() callable."""
    import functools
    import inspect
    saved = {}

    def wrap_depth(fn):
        sig = inspect.signature(fn)
        @functools.wraps(fn)
        def f(*a, **k):
            try:
                b = sig.bind(*a, **k); b.apply_defaults()
                x = float(b.arguments['x'])
                b.arguments['x'] = x + _shift_into_crop(x - 12, x + 34 + 150)
            except Exception:
                return fn(*a, **k)
            return fn(*b.args, **b.kwargs)
        return f

    def wrap_pressure(fn):
        sig = inspect.signature(fn)
        @functools.wraps(fn)
        def f(*a, **k):
            try:
                b = sig.bind(*a, **k); b.apply_defaults()
                x = float(b.arguments['x']); r = float(b.arguments['r'])
                b.arguments['x'] = x + _shift_into_crop(x - r - 14, x + r + 14)
            except Exception:
                return fn(*a, **k)
            return fn(*b.args, **b.kwargs)
        return f

    def wrap_scale(fn):
        sig = inspect.signature(fn)
        @functools.wraps(fn)
        def f(*a, **k):
            try:
                b = sig.bind(*a, **k); b.apply_defaults()
                x = float(b.arguments['x']); w = float(b.arguments['w'])
                w = min(w, CROP_SAFE_R - CROP_SAFE_L - 8)
                b.arguments['w'] = w
                b.arguments['x'] = x + _shift_into_crop(x, x + w)
            except Exception:
                return fn(*a, **k)
            return fn(*b.args, **b.kwargs)
        return f

    def wrap_callout(fn):
        sig = inspect.signature(fn)
        if 'lx' not in sig.parameters or 'title' not in sig.parameters:
            return fn  # older callout signature: leave as is
        import engine as _E
        @functools.wraps(fn)
        def f(*a, **k):
            try:
                b = sig.bind(*a, **k); b.apply_defaults()
                lx = float(b.arguments['lx'])
                title = str(b.arguments.get('title') or '').upper()
                value = b.arguments.get('value', '')
                t_w = max(_E.tw(title, 24, 'black'), _E.tw(str(value), 36, 'anton') if value else 0) + 44
                bw = max(160, min(420, t_w))
            except Exception:
                return fn(*a, **k)
            half = bw / 2 + 6  # pop-in stays <= 1.0 scale
            b.arguments['lx'] = lx + _shift_into_crop(lx - half, lx + half)
            return fn(*b.args, **b.kwargs)
        return f

    wrappers = {'depth_meter': wrap_depth, 'pressure_gauge': wrap_pressure,
                'scale_bar': wrap_scale, 'callout': wrap_callout}
    for name in _CROP_WIDGETS:
        fn = getattr(scenes, name, None)
        if fn is None:
            continue
        try:
            wrapped = wrappers[name](fn)
            saved[name] = fn
            setattr(scenes, name, wrapped)
        except Exception:
            pass

    def restore():
        for name, fn in saved.items():
            setattr(scenes, name, fn)
    return restore


def _draw_hook_header(c, E, kicker, hook_text, t, accent):
    """Bold 4-7 word muted hook header inside Google's vertical safe box (x 48..888, y >= 288)."""
    pop = E.lerp(0.94, 1.0, E.eout(E.clamp(t / 0.18)))
    c.save()
    c.translate(SAFE_CX, HOOK_Y)
    c.scale(pop, pop)
    kt = str(kicker or 'SCIENCE MYSTERY').upper()[:24]
    kw = min(SAFE_W - 40, E.tw(kt, 26, 'black') + 38)
    E.rrect(c, -kw / 2, -88, kw / 2, -46, 20, E.P('#060C18', 0.78))
    E.rrect(c, -kw / 2, -88, kw / 2, -46, 20, E.P(accent, 0.85, stroke=2.5))
    E.text(c, kt, 0, -58, 26, 'black', accent)

    ht = hook_text.upper()
    max_w = SAFE_W - 36
    lines = E.wrap(ht, 56, max_w, 'anton')
    if len(lines) > 2:
        lines = E.wrap(ht, 46, max_w, 'anton')[:2]
        sz = 46
    else:
        sz = 56
    for idx, ln in enumerate(lines):
        E.text(c, ln, 0, 8 + idx * (sz + 8), sz, 'anton', '#FFFFFF', stroke=10, stroke_col='#040812', shadow=0.5)
    c.restore()


def _draw_word_captions(c, E, chunk_words, t, accent):
    """Natural phrase-grouped kinetic captions strictly inside Google's safe box (x 48..888, y 288..1248)."""
    size = 68
    max_w = SAFE_W - 56
    # Word gap must survive the dark outline (stroke 13 on the active word, 10 on the rest) plus the
    # 1.12 pop of the active word, otherwise neighbours visually merge (e.g. "FROMINDUSTRIAL").
    def _space(sz):
        return E.tw(' ', sz, 'anton') + 14 + 0.20 * sz
    space = _space(size)
    while True:
        widths = [E.tw(w.upper(), size, 'anton') for (w, _, _) in chunk_words]
        total = sum(widths) + space * max(0, len(widths) - 1)
        if total <= max_w or size <= 40:
            break
        size -= 4
        space = _space(size)

    y = CAPTION_Y
    pad_x, pad_y = 26, 20
    box_x0 = max(SAFE_X_MIN, SAFE_CX - total / 2 - pad_x)
    box_x1 = min(SAFE_X_MAX, SAFE_CX + total / 2 + pad_x)
    E.rrect(c, box_x0, y - size - pad_y + 10, box_x1, min(SAFE_Y_MAX - 24, y + pad_y + 4), 24, E.P('#040812', 0.58))

    x = SAFE_CX - total / 2
    for (w, ws, we), wd in zip(chunk_words, widths):
        # Half-open window: the +0.06 s tail used to overlap the next word's start, so two neighbours were
        # both "active" (both scaled 1.12) at a word boundary and ran into each other.
        active = ws <= t < we or (we == chunk_words[-1][2] and ws <= t <= we + 0.06)
        is_key = any(ch.isdigit() for ch in w) or w.strip('.,!?:') in E.HIGHLIGHT
        col_w = '#FFD21F' if active else (accent if is_key else '#FFFFFF')
        sc_w = 1.12 if active else 1.0
        c.save()
        c.translate(x + wd / 2, y)
        c.scale(sc_w, sc_w)
        E.text(c, w.upper(), 0, 0, size, 'anton', col_w, stroke=13 if active else 10, stroke_col='#040812', shadow=0.45)
        c.restore()
        x += wd + space


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('ep')
    ap.add_argument('--count', type=int, default=0, help='Override number of Shorts to render')
    A = ap.parse_args(argv)

    EP, BUILD, S = episode(A.ep)
    T = timeline(BUILD)

    import skia
    import engine as E
    import scenekit
    import beatsync

    scenekit.BEATS[:] = beatsync.load(BUILD)
    E.YEL = CHANNEL.get('accent', E.YEL)
    E.HIGHLIGHT.update(S.get('highlight', []))

    import scenes

    audio_src = os.path.join(BUILD, 'mix.m4a')
    if not os.path.exists(audio_src):
        audio_src = os.path.join(BUILD, 'final.mp4')
    if not os.path.exists(audio_src):
        audio_src = os.path.join(BUILD, 'mix.wav')
    if not os.path.exists(audio_src):
        sys.exit('Missing build/mix.m4a or build/final.mp4. Run mix.py / assemble.py first.')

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

    def render_short(k, sid):
        sc = by_id[sid]
        C = scenekit.Ctx(sc)
        win_start, win_end = _choose_window(sc)
        dur = round(win_end - win_start, 2)
        n_frames = max(1, int(round(dur * FPS)))
        word_spans = _build_word_spans(sc, win_start, win_end)
        hook_txt = _hook_header_text(sc, S=S, topic=topic)
        kicker = sc.get('tag') or 'INSIDE OUT'

        short_builders = getattr(scenes, 'SHORT_BUILDERS', {})
        native_fn = short_builders.get(sid)(C) if sid in short_builders else None
        # Cropped Shorts: keep gauges / scale bars / callouts inside the visible centre strip (see above).
        restore_widgets = _install_crop_safe_widgets(scenes) if native_fn is None else (lambda: None)
        try:
            scene_fn = None if native_fn else scenes.BUILDERS[sid](C)
        except BaseException:
            restore_widgets()
            raise

        src_surf = skia.Surface(E.W, E.H) if scene_fn else None
        src_c = src_surf.getCanvas() if src_surf else None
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
        frame0_snap = None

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
                x0, y0, x1, y1 = _vertical_crop_rect(E.W, E.H, t, bp=bp)
                c.drawImageRect(snap, skia.Rect(x0, y0, x1, y1), skia.Rect(0, 0, VW, VH), SAMP)

            # Subtle top/bottom readability vignettes inside the full-bleed vertical frame
            c.drawRect(skia.Rect(0, 0, VW, 520), E.P(shader=E.lin(0, 0, 0, 520, [('#040812', 0.68), ('#040812', 0.0)])))
            c.drawRect(skia.Rect(0, 980, VW, 1340), E.P(shader=E.lin(0, 980, 0, 1340, [('#040812', 0.0), ('#040812', 0.55)])))

            # Bold 4-7 word muted hook header inside safe box (0.00s immediate hook!)
            _draw_hook_header(c, E, kicker, hook_txt, t, E.YEL)

            # Natural phrase-grouped kinetic captions strictly inside Google's safe box (x 48..888, y 288..1248)
            for (cs, ce, cwords) in word_spans:
                if cs <= t < ce:
                    _draw_word_captions(c, E, cwords, t, E.YEL)
                    break

            # Subtle channel handle watermark strictly inside safe zone (y=1236 <= 1500, zero progress bar)
            E.text(c, CHANNEL['handle'], SAFE_CX, HANDLE_Y, 26, 'bold', '#CBD5E1', a=0.72)

            if f == 0:
                frame0_snap = out_surf.makeImageSnapshot()
            elif frame0_snap is not None and (dur - t) <= LOOP_BLEND_S:
                # Loopable visual beat back to Frame 0 so replays feel seamless
                blend = E.clamp(1.0 - (dur - t) / LOOP_BLEND_S)
                c.drawImage(frame0_snap, 0, 0, skia.SamplingOptions(), E.P('#FFFFFF', blend * 0.85))

            if f == mid_frame_idx:
                preview_arr = out_arr[:, :, :3].copy()

            proc.stdin.write(out_arr.tobytes())

        restore_widgets()   # frames are drawn; put the scene's original helpers back
        proc.stdin.close()
        rc = proc.wait()
        if rc != 0:
            raise RuntimeError('ffmpeg video encode failed for short%d (rc=%d)' % (k, rc))

        run(['ffmpeg', '-y', '-loglevel', 'error',
             '-i', tmp_v,
             '-ss', '%.3f' % win_start, '-t', '%.3f' % dur, '-i', audio_src,
             '-map', '0:v:0', '-map', '1:a:0',
             '-c:v', 'copy',
             '-af', 'afade=t=in:st=0:d=0.08,afade=t=out:st=%.2f:d=0.08' % max(0.08, dur - 0.08),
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


if __name__ == '__main__':
    main()
