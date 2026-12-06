"""Paths and small helpers shared by the pipeline scripts.

Every script takes the episode folder as its first argument, e.g.
    python engine/render.py episodes/ep02-deep-sea-diver
and keeps all generated files in <episode>/build/ (git-ignored).
"""
import json
import os
import subprocess
import sys

ENGINE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(ENGINE)
MODELS = os.environ.get('TLU_MODELS', os.path.join(os.path.expanduser('~'), '.cache', 'tlu-models'))
CHANNEL = json.load(open(os.path.join(REPO, 'channel.json')))
REMOTE = CHANNEL['remote']
RAW = CHANNEL['raw']

if ENGINE not in sys.path:
    sys.path.insert(0, ENGINE)


def episode(path):
    """Return (episode_dir, build_dir, script) and put the episode folder on sys.path."""
    ep = os.path.abspath(path)
    if not os.path.exists(os.path.join(ep, 'script.json')):
        sys.exit('No script.json in %s' % ep)
    build = os.path.join(ep, 'build')
    os.makedirs(build, exist_ok=True)
    if ep not in sys.path:
        sys.path.insert(0, ep)
    script = json.load(open(os.path.join(ep, 'script.json')))
    return ep, build, script


def timeline(build):
    p = os.path.join(build, 'timeline.json')
    if not os.path.exists(p):
        sys.exit('No timeline.json yet. Run engine/make_vo.py first.')
    return json.load(open(p))


def run(cmd, **kw):
    print('+', ' '.join(cmd) if isinstance(cmd, list) else cmd, flush=True)
    return subprocess.run(cmd, check=True, **kw)


def fmt_ts(sec):
    sec = int(sec)
    return '%d:%02d' % (sec // 60, sec % 60) if sec < 3600 else '%d:%02d:%02d' % (sec // 3600, sec // 60 % 60, sec % 60)


_SMALL = {'a', 'an', 'and', 'as', 'at', 'but', 'by', 'for', 'in', 'of', 'on', 'or', 'the', 'to', 'vs', 'via'}


def headline(text):
    """Title-case a chapter name for a Short title, keeping small words lower and acronyms/numbers as written:
    'Four 30-ton propellers' -> 'Four 30-Ton Propellers', 'Stopping in 300 feet' -> 'Stopping in 300 Feet'."""
    words = text.split(' ')
    out = []
    for i, w in enumerate(words):
        if i and w.lower() in _SMALL:
            out.append(w.lower())
            continue
        out.append('-'.join(p[:1].upper() + p[1:] if p[:1].isalpha() else p for p in w.split('-')))
    return ' '.join(out)


def short_title(video_title, tag, name):
    """Inside Out Short title: the part first (it is what the Short shows, and it keeps the 7 Shorts from looking
    identical where titles are cut short), then the video title for search.
    'The Catapult: An Electric Slingshot | How a Nuclear Aircraft Carrier Actually Works #shorts'
    (Before Dec 2026 this copied What If's question format and printed 'How a ... Works? The Catapult: ...'.)"""
    part = '%s: %s' % ((tag or '').title(), headline(name)) if tag else headline(name)
    title = '%s | %s #shorts' % (part, video_title.rstrip('?').strip())
    if len(title) > 100:
        title = '%s #shorts' % part
    return title[:100]
