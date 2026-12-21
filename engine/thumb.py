"""Thumbnail -> build/thumbnail.jpg (1280x720): bright payoff-art hero thumbnail.

Usage: python engine/thumb.py EP
Builds from bright 25%/50%/75% payoff art (never dark stills), max 3 visual elements:
  1. Bright, zoomed hero subject (>=40% frame height)
  2. Compact top-left pill badge (whole words)
  3. Bold 2-4 word uppercase headline anchored clear of the bottom-right timestamp corner
Never clips words mid-text.
"""
import os
import subprocess
import sys

import numpy as np

from common import CHANNEL, ENGINE, episode, timeline


def _whole_words(text_val, max_words=4, max_chars=28):
    words = [w for w in str(text_val or '').upper().strip().split() if w]
    out = []
    for w in words[:max_words]:
        cand = ' '.join(out + [w])
        if out and len(cand) > max_chars:
            break
        out.append(w)
    return ' '.join(out)


def _mean_luma(img_path):
    import PIL.Image as I
    arr = np.asarray(I.open(img_path).convert('RGB'), dtype=np.float32)
    luma = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    return float(luma.mean())


def _lift_if_dim(img_path, target_luma=72.0):
    """If a still is still slightly dim, apply a clean exposure/contrast lift so the thumbnail pops."""
    import PIL.Image as I
    import PIL.ImageEnhance as IE
    im = I.open(img_path).convert('RGB')
    arr = np.asarray(im, dtype=np.float32)
    luma = float((0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]).mean())
    if luma < target_luma and luma > 1.0:
        boost = min(1.55, target_luma / luma)
        im = IE.Brightness(im).enhance(boost)
        im = IE.Contrast(im).enhance(1.12)
        im = IE.Color(im).enhance(1.15)
        lifted = img_path + '.bright.jpg'
        im.save(lifted, quality=94)
        return lifted
    return img_path


def _pick_bright_payoff_still(ep, build, T, spec):
    """Render clean payoff candidates (25%/50%/75% marks + script thumb spec) and pick the brightest hero still."""
    total_dur = float(T.get('total') or (T['scenes'][-1]['end'] if T.get('scenes') else 0.0))
    marks = []
    for frac in (0.50, 0.25, 0.75):
        gt = total_dur * frac
        for sc in T['scenes']:
            if sc['start'] <= gt < sc['end']:
                marks.append((sc['id'], max(0.5, gt - sc['start'])))
                break
    for key in ('right', 'left'):
        pair = spec.get(key)
        if isinstance(pair, (list, tuple)) and len(pair) == 2:
            marks.append((str(pair[0]), float(pair[1])))

    seen = set()
    candidates = []
    for sid, lt in marks:
        k = (sid, round(lt, 1))
        if k in seen:
            continue
        seen.add(k)
        out = subprocess.run(
            [sys.executable, os.path.join(ENGINE, 'render.py'), ep, '--still', '%s:%.2f' % (sid, lt), '--clean'],
            check=True, capture_output=True, text=True,
        ).stdout.strip().splitlines()[-1]
        if os.path.exists(out):
            candidates.append((_mean_luma(out), out, sid))

    if not candidates:
        raise RuntimeError('Failed to render any candidate thumbnail stills')
    candidates.sort(key=lambda item: item[0], reverse=True)
    _, best_path, best_sid = candidates[0]
    return _lift_if_dim(best_path), best_sid


def main(ep_arg):
    EP, BUILD, S = episode(ep_arg)
    T = timeline(BUILD)
    import skia
    import engine as E

    E.YEL = CHANNEL.get('accent', E.YEL)
    spec = S.get('thumb', {})
    hero_path, best_sid = _pick_bright_payoff_still(EP, BUILD, T, spec)

    raw_word = (spec.get('word') or S.get('topic', '')).upper().strip()
    word = _whole_words(raw_word, max_words=4, max_chars=26) or 'INSIDE OUT'

    tags = {s['id']: (s.get('tag') or 'INSIDE OUT') for s in T['scenes']}
    badge_txt = _whole_words(spec.get('right_label') or tags.get(best_sid) or 'INSIDE OUT', max_words=2, max_chars=18) or 'INSIDE OUT'

    TW, TH = 1280, 720
    surf = skia.Surface(TW, TH)
    c = surf.getCanvas()
    c.clear(skia.ColorBLACK)
    SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

    # Element 1: Bright zoomed hero payoff art (subject >=40% frame height, subtle punch-in crop)
    img = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(hero_path))
    src = skia.Rect(140, 50, 1780, 972)
    c.drawImageRect(img, src, skia.Rect(0, 0, TW, TH), SAMP)

    # Clean light-touch edge gradients so text pops without darkening the center subject
    c.drawRect(skia.Rect(0, 0, TW, 135), E.P(shader=E.lin(0, 0, 0, 135, [('#040812', 0.62), ('#040812', 0.0)])))
    c.drawRect(skia.Rect(0, TH - 210, TW, TH), E.P(shader=E.lin(0, TH - 210, 0, TH, [('#040812', 0.0), ('#040812', 0.84)])))

    # Element 2: Compact top-left pill badge (whole words, zero overlap)
    bsz = 40
    bw = E.tw(badge_txt, bsz, 'anton') + 44
    E.rrect(c, 42, 34, 42 + bw, 96, 14, E.P(E.YEL, 0.96))
    E.text(c, badge_txt, 42 + bw / 2, 79, bsz, 'anton', '#05070D')

    # Element 3: Bold 2-4 word uppercase headline clear of bottom-right timestamp corner (x: 1030..1280, y: 615..720)
    max_w = TW - 310  # right edge <= 1016px
    size = 136
    while E.tw(word, size, 'anton') > max_w and size > 56:
        size -= 6
    E.text(c, word, 46, TH - 46, size, 'anton', '#FFFFFF', align='left', stroke=14, stroke_col='#040812', shadow=0.55)

    snap = surf.makeImageSnapshot()
    out = os.path.join(BUILD, 'thumbnail.jpg')
    snap.save(out, skia.kJPEG, 92)
    print(out, '%.0f KB' % (os.path.getsize(out) / 1e3))


if __name__ == '__main__':
    main(sys.argv[1])
