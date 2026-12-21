"""Thumbnail -> build/thumbnail.jpg (1280x720): high-contrast 2D science split or hero cutaway.

Usage: python engine/thumb.py EP
Uses script.json "thumb": {"left": ["scene_id", seconds], "right": ["scene_id", seconds], "word": "WHY?!"}
Hardened against overlapping/garbled text: strict bounding boxes, max 2-word top badges, clean bottom hook.
"""
import os
import subprocess
import sys

from common import ENGINE, episode, timeline

EP, BUILD, S = episode(sys.argv[1])
T = timeline(BUILD)
import skia  # noqa: E402
import engine as E  # noqa: E402

levels = [s for s in T['scenes'] if s['level'] >= 1 and not s.get('close')]
from common import CHANNEL  # noqa: E402
E.YEL = CHANNEL.get('accent', E.YEL)
spec = S.get('thumb', {})
left = spec.get('left') or [levels[0]['id'], (levels[0]['end'] - levels[0]['start']) * 0.55]
right = spec.get('right') or [levels[-1]['id'], (levels[-1]['end'] - levels[-1]['start']) * 0.55]
raw_word = (spec.get('word') or S.get('topic', '')).upper().strip()
# Keep bottom hook ultra-punchy (max 3 words) so it never wraps or overlaps at 168x94 mobile size
word = ' '.join(raw_word.split()[:3])

files = []
for sid, t in (left, right):
    out = subprocess.run([sys.executable, os.path.join(ENGINE, 'render.py'), EP, '--still', '%s:%s' % (sid, t), '--clean'],
                         check=True, capture_output=True, text=True).stdout.strip().splitlines()[-1]
    files.append(out)

TW, TH = 1280, 720
surf = skia.Surface(TW, TH)
c = surf.getCanvas()
c.clear(skia.ColorBLACK)
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


def half(img_path, side):
    img = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(img_path))
    # Frame the centered 1080x1080 square of the 1920x1080 still cleanly into each half
    src = skia.Rect(420, 0, 1500, 1080)
    x0 = 0 if side == 'L' else TW / 2
    c.save()
    p = skia.Path()
    if side == 'L':
        p.addPoly([(0, 0), (TW / 2 + 34, 0), (TW / 2 - 34, TH), (0, TH)], True)
    else:
        p.addPoly([(TW / 2 + 34, 0), (TW, 0), (TW, TH), (TW / 2 - 34, TH)], True)
    c.clipPath(p, doAntiAlias=True)
    c.drawImageRect(img, src, skia.Rect(x0 - 34, 0, x0 + TW / 2 + 34, TH), SAMP)
    c.restore()


half(files[0], 'L')
half(files[1], 'R')

# Clean top and bottom contrast gradients
c.drawRect(skia.Rect(0, 0, TW, 170), E.P(shader=E.lin(0, 0, 0, 170, [('#040812', 0.78), ('#040812', 0.0)])))
c.drawRect(skia.Rect(0, TH - 245, TW, TH), E.P(shader=E.lin(0, TH - 245, 0, TH, [('#040812', 0.0), ('#040812', 0.90)])))

# Crisp glowing divider
bar = skia.Path()
bar.addPoly([(TW / 2 + 27, 0), (TW / 2 + 41, 0), (TW / 2 - 27, TH), (TW / 2 - 41, TH)], True)
c.drawPath(bar, E.P(E.YEL))


def label(s, x, y, fg, bg, max_w=480):
    s = ' '.join(str(s or '').upper().split()[:2])
    if not s:
        return
    size = 66
    while E.tw(s, size, 'anton') > max_w - 44 and size > 36:
        size -= 4
    w = E.tw(s, size, 'anton')
    E.rrect(c, x - w / 2 - 24, y - size * 0.94, x + w / 2 + 24, y + size * 0.22, 14, E.P(bg, 0.95))
    E.text(c, s, x, y, size, 'anton', fg)


tags = {s['id']: (s.get('tag') or 'PART %d' % s['level']) for s in T['scenes']}
label(spec.get('left_label') or tags[left[0]], TW * 0.24, 96, '#FFFFFF', '#0B1324')
label(spec.get('right_label') or tags[right[0]], TW * 0.76, 96, '#05070D', E.YEL)

# Giant crisp bottom hook word
size = 152
while E.tw(word, size, 'anton') > TW - 110 and size > 64:
    size -= 6
E.text(c, word, TW / 2, TH - 46, size, 'anton', '#FFFFFF', stroke=15, stroke_col='#040812', shadow=0.6)

img = surf.makeImageSnapshot()
out = os.path.join(BUILD, 'thumbnail.jpg')
img.save(out, skia.kJPEG, 92)
print(out, '%.0f KB' % (os.path.getsize(out) / 1e3))
