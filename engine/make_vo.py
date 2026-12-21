"""Voiceover: batched Gemini Flash TTS (or Kokoro fallback: see engine/tts.py), then build/timeline.json with exact timings.

Usage: python engine/make_vo.py episodes/epNN-slug

Line format in script.json: ["text the voice says", "caption text (optional)"].
Spell numbers out in the first string ("three hundred and seventy"), use digits in the caption ("370").
Short lines (3 words or fewer, like "Ever." or "Right now.") get a crisp dramatic beat around them.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

SR = 24000
INTRO_LEAD_S = 0.25
CHAPTER_LEAD_S = 0.75
OUTRO_LEAD_S = 0.40
LINE_GAP_S = 0.18
DRAMATIC_GAP_S = 0.42
INTRO_TAIL_S = 0.45
CHAPTER_TAIL_S = 0.65
OUTRO_TAIL_S = 0.50


def trim(x, thr=0.004):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    a = max(0, idx[0] - int(0.03 * SR))
    b = min(len(x), idx[-1] + int(0.06 * SR))
    return x[a:b]


def cap_of(ln):
    return ln[1] if len(ln) > 1 and ln[1] else ln[0]


def dramatic(ln):
    c = cap_of(ln)
    return len(c.split()) <= 3 or (len(ln) > 2 and ln[2] == 'beat')


def scene_lead(sc, first_id, last_id):
    if sc['id'] == first_id:
        return INTRO_LEAD_S
    if sc['id'] == last_id:
        return OUTRO_LEAD_S
    return CHAPTER_LEAD_S


def line_gap(ln, nxt):
    return DRAMATIC_GAP_S if (dramatic(ln) or (nxt is not None and dramatic(nxt))) else LINE_GAP_S


def main(ep_arg):
    from common import MODELS, episode
    import tts

    ep, build, S = episode(ep_arg)
    os.makedirs(os.path.join(build, 'vo'), exist_ok=True)
    all_texts = [ln[0] for sc in S['scenes'] for ln in sc['lines']]
    batch_sizes = [len(sc['lines']) for sc in S['scenes']]
    engine, clips = tts.synth_all(all_texts, S, MODELS, batch_sizes=batch_sizes)
    print('VOICE ENGINE:', engine, flush=True)
    clips = iter(clips)

    first_id = S['scenes'][0]['id']
    last_id = S['scenes'][-1]['id']
    tl = {'sr': SR, 'title': S.get('title', ''), 'scenes': []}
    t = 0.0
    for si, sc in enumerate(S['scenes']):
        lead = scene_lead(sc, first_id, last_id)
        start = t
        cur = t + lead
        lines = []
        for li, ln in enumerate(sc['lines']):
            cap = cap_of(ln)
            s = trim(next(clips))
            fn = os.path.join(build, 'vo', '%02d_%02d.wav' % (si, li))
            sf.write(fn, s, SR)
            d = len(s) / SR
            lines.append({'file': fn, 'start': round(cur, 3), 'dur': round(d, 3), 'cap': cap})
            nxt = sc['lines'][li + 1] if li + 1 < len(sc['lines']) else None
            gap = line_gap(ln, nxt)
            cur += d + gap
            print(si, li, round(d, 2), cap[:60], flush=True)
        if sc['id'] == first_id:
            default_tail = INTRO_TAIL_S
        elif sc['id'] == last_id:
            default_tail = OUTRO_TAIL_S
        else:
            default_tail = CHAPTER_TAIL_S
        end = cur - LINE_GAP_S + float(sc.get('tail', default_tail))
        tl['scenes'].append({
            'id': sc['id'],
            'level': sc['level'],
            'name': sc['name'],
            'tag': sc.get('tag'),
            'close': sc['id'] == last_id,
            'fact': sc.get('fact'),
            'fact_at': sc.get('fact_at'),
            'start': round(start, 3),
            'end': round(end, 3),
            'lines': lines,
        })
        t = end
    tl['total'] = round(t, 3)
    json.dump(tl, open(os.path.join(build, 'timeline.json'), 'w'), indent=1)
    print('TOTAL %.1f s' % t)


if __name__ == '__main__':
    main(sys.argv[1])
