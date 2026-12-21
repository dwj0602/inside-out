"""Checks build/final.mp4, build/thumbnail.jpg and meta.json before publishing. Exits 1 if anything fails.

Usage: python engine/validate.py EP
Also saves 8 frames sampled across the final video to build/check/ - look at them before publishing.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np

from common import CHANNEL, episode, timeline

MIN_DURATION_SEC = int(os.environ.get('MIN_DURATION_SEC') or CHANNEL.get('min_duration_sec') or 480)
MAX_DURATION_SEC = int(os.environ.get('MAX_DURATION_SEC') or CHANNEL.get('max_duration_sec') or 890)
MAX_INTRO_SEC = 15.0
MAX_DARK_PIXEL_RATIO = 0.75
MIN_FRAME_DIFF = 1.5


def validate_title(title):
    """Validate packaging title rules: no trailing '?', 25..80 chars (target 40..70), no < or >."""
    t = str(title or '').strip()
    errs = []
    if not (25 <= len(t) <= 80):
        errs.append('title length must be 25..80 chars (target 40..70), got %d: %r' % (len(t), t))
    if '<' in t or '>' in t:
        errs.append('title must not contain < or >: %r' % t)
    if t.endswith('?'):
        errs.append('title must NOT end with a trailing "?": %r (use declarative stakes like "Inside X" or "How X Actually...")' % t)
    return errs


def check_frames_motion_and_brightness(image_paths, max_dark_ratio=MAX_DARK_PIXEL_RATIO, min_diff=MIN_FRAME_DIFF, dark_luma=28.0):
    """Check a sequence of rendered still frames for >75% dark pixels or frozen/static motion.

    Returns (ok, issues_list, stats_dict).
    """
    import PIL.Image as I
    arrays = []
    dark_ratios = []
    for p in image_paths:
        if not os.path.exists(p):
            continue
        im = I.open(p).convert('RGB').resize((320, 180))
        arr = np.asarray(im, dtype=np.float32)
        luma = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
        dark_ratios.append(float((luma < dark_luma).mean()))
        arrays.append(arr)
    if not arrays:
        return False, ['no frames found to check'], {}

    mean_dark = float(np.mean(dark_ratios))
    diffs = []
    for a, b in zip(arrays[:-1], arrays[1:]):
        diffs.append(float(np.abs(a - b).mean()))
    max_diff = float(max(diffs)) if diffs else 0.0
    mean_diff = float(np.mean(diffs)) if diffs else 0.0

    issues = []
    if mean_dark > max_dark_ratio:
        issues.append('too dark: %.0f%% dark pixels (limit <= %.0f%%)' % (mean_dark * 100.0, max_dark_ratio * 100.0))
    if len(arrays) >= 2 and max_diff < min_diff:
        issues.append('frozen/static frames: max frame diff %.2f (min %.2f)' % (max_diff, min_diff))
    return (not issues), issues, {
        'mean_dark_ratio': round(mean_dark, 3),
        'mean_diff': round(mean_diff, 3),
        'max_diff': round(max_diff, 3),
    }


def main(ep_arg):
    EP, BUILD, S = episode(ep_arg)
    T = timeline(BUILD)
    final = os.path.join(BUILD, 'final.mp4')
    thumb = os.path.join(BUILD, 'thumbnail.jpg')
    fails, notes = [], []

    def check(ok, msg):
        (notes if ok else fails).append(('OK   ' if ok else 'FAIL ') + msg)

    if not os.path.exists(final):
        sys.exit('FAIL build/final.mp4 does not exist')

    pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', final],
                                   capture_output=True, text=True, check=True).stdout)
    v = [s for s in pr['streams'] if s['codec_type'] == 'video']
    a = [s for s in pr['streams'] if s['codec_type'] == 'audio']
    dur = float(pr['format']['duration'])
    size_mb = os.path.getsize(final) / 1e6
    check(len(v) == 1 and v[0]['width'] == 1920 and v[0]['height'] == 1080, 'video is 1920x1080')
    check(len(v) == 1 and v[0].get('r_frame_rate') in ('30/1', '30000/1000'), 'video is 30 fps (%s)' % (v[0].get('r_frame_rate') if v else '-'))
    check(len(a) == 1 and a[0]['codec_name'] == 'aac', 'one AAC audio track')
    check(abs(dur - T['total']) < 1.5, 'duration %.1fs matches timeline %.1fs' % (dur, T['total']))
    check(MIN_DURATION_SEC <= dur <= MAX_DURATION_SEC,
          'duration %.1f min (between %ds mid-roll floor and %ds unverified cap)' % (dur / 60, MIN_DURATION_SEC, MAX_DURATION_SEC))

    # Intro cold open <= 10s
    if T.get('scenes'):
        intro_dur = float(T['scenes'][0]['end']) - float(T['scenes'][0]['start'])
        check(intro_dur <= MAX_INTRO_SEC, 'intro cold open %.1fs (<= %.1fs)' % (intro_dur, MAX_INTRO_SEC))

    check(size_mb < 240, 'file size %.1f MB is under the 240 MB Make limit' % size_mb)
    check(size_mb < 99, 'file size %.1f MB is under GitHub\'s 100 MB file limit (media branch push)' % size_mb)

    # loudness
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    mI = re.findall(r'I:\s+(-?[\d.]+) LUFS', r)
    lufs = float(mI[-1]) if mI else -99
    check(-16.5 <= lufs <= -12.0, 'loudness %.1f LUFS (target -14)' % lufs)

    # long black or frozen stretches (tightened freeze detect to 5s)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-vf',
                        'blackdetect=d=1.2:pix_th=0.06,freezedetect=n=0.001:d=5', '-an', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    blacks = [(float(s), float(e)) for s, e in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', r)]
    blacks = [b for b in blacks if b[0] > 1.0 and b[1] < dur - 1.5]
    check(not blacks, 'no black stretches over 1.2 s inside the video %s' % (blacks[:3] if blacks else ''))
    freezes = re.findall(r'freeze_start: ([\d.]+)', r)
    check(not freezes, 'no frozen picture for 5 s or more %s' % (freezes[:3] if freezes else ''))

    # silence in the middle (voice missing)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', final, '-af', 'silencedetect=n=-45dB:d=4', '-vn', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    sil = re.findall(r'silence_start: ([\d.]+)', r)
    sil = [float(s) for s in sil if 2.0 < float(s) < dur - 3]
    check(not sil, 'no silent gaps of 4 s or more %s' % (sil[:3] if sil else ''))

    # thumbnail
    if os.path.exists(thumb):
        tsz = os.path.getsize(thumb) / 1e6
        tp = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', thumb],
                                       capture_output=True, text=True).stdout)['streams'][0]
        check(tp['width'] == 1280 and tp['height'] == 720 and tsz < 2.0, 'thumbnail 1280x720 under 2 MB')
    else:
        check(False, 'build/thumbnail.jpg exists')

    # shorts
    sj = os.path.join(BUILD, 'shorts.json')
    if os.path.exists(sj):
        for sh in json.load(open(sj)):
            f = os.path.join(BUILD, sh['file'])
            if not os.path.exists(f):
                check(False, '%s exists' % sh['file'])
                continue
            sp = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f],
                                           capture_output=True, text=True).stdout)
            sv = [x for x in sp['streams'] if x['codec_type'] == 'video']
            sd = float(sp['format']['duration'])
            check(os.path.getsize(f) < 99e6, '%s is under GitHub\'s 100 MB file limit' % sh['file'])
            check(sv and sv[0]['width'] == 1080 and sv[0]['height'] == 1920 and 15 <= sd <= 60,
                  '%s is vertical 1080x1920, %.1fs (15-60 s)' % (sh['file'], sd))
    else:
        check(False, 'build/shorts.json exists (run engine/shorts.py)')

    # metadata
    mp = os.path.join(EP, 'meta.json')
    if os.path.exists(mp):
        M = json.load(open(mp))
        title = M.get('title', '')
        t_errs = validate_title(title)
        check(not t_errs, 'title ok: %r %s' % (title, ('; '.join(t_errs)) if t_errs else ''))
        intro = M.get('description', '')
        check(40 <= len(intro) <= 1500 and '<' not in intro and '>' not in intro, 'description intro length/characters ok')
        check(isinstance(M.get('tags', []), list) and sum(len(t) for t in M.get('tags', [])) < 450, 'tags list under 450 characters')
        check(len(M.get('sources', [])) >= 3, 'at least 3 sources listed (%d)' % len(M.get('sources', [])))
    else:
        check(False, 'meta.json exists')

    # scene structure
    lv = [s['level'] for s in S['scenes'][1:-1]]
    n = len(lv)
    check(CHANNEL['min_chapters'] <= n <= CHANNEL['max_chapters'] and lv == list(range(1, n + 1)) and all(s.get('tag') for s in S['scenes'][1:-1]),
          'chapters 1-%d in order, each with a tag (%d-%d allowed)' % (n, CHANNEL['min_chapters'], CHANNEL['max_chapters']))

    # sample frames for a last look + programmatic brightness/motion gate
    cd = os.path.join(BUILD, 'check')
    os.makedirs(cd, exist_ok=True)
    sampled = []
    for i in range(8):
        t = dur * (i + 0.5) / 8
        out_jpg = os.path.join(cd, 'f%d_%05.1f.jpg' % (i, t))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '%.2f' % t, '-i', final, '-frames:v', '1',
                        '-vf', 'scale=960:-2', out_jpg])
        sampled.append(out_jpg)
    ok_vis, vis_issues, vis_stats = check_frames_motion_and_brightness(sampled)
    check(ok_vis, 'sampled frames bright & animated %s %s' % (vis_stats, '; '.join(vis_issues)))

    print('\n'.join(notes + fails))
    print('Frames to look at:', cd)
    if fails:
        print('\nVALIDATION FAILED (%d)' % len(fails))
        sys.exit(1)
    print('\nVALIDATION PASSED')


if __name__ == '__main__':
    main(sys.argv[1])
