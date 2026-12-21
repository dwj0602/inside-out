"""Voice engines for make_vo.py (2026 Overhaul: Batched $0 Gemini Flash TTS + Kokoro fallback).

Supported engines (configured via channel.json or episode script.json "tts" block):
  1. "gemini" (default for Inside Out):
     Uses Gemini 3.8 Flash TTS on v1beta REST API (gemini-3.8-flash-lite-tts, with automatic
     model fallback to gemini-3.8-flash-tts and gemini-2.5-flash-preview-tts) when GEMINI_API_KEY
     is set in the environment.
     Batches multiple narration lines per request (e.g. 1 request per chapter -> ~8-10 requests
     per episode instead of 50+), then splits audio cleanly on silence valleys back into per-line
     clips. Detects daily 429 quota limits case-insensitively ("per day" / "PerDay" / "daily")
     so exhausted models fail over immediately instead of burning retries.
     If GEMINI_API_KEY is unset or any Gemini TTS call fails after fallback, the WHOLE episode
     gracefully falls back to local Kokoro TTS so one video never mixes voices.
  2. "kokoro": free local ONNX voice engine (needs no API key).
  3. "qwen": DashScope Qwen TTS (legacy support when DASHSCOPE_API_KEY is set).

Never prints or commits API keys.
"""
import base64
import io
import json
import os
import time
import urllib.error
import urllib.request

import numpy as np
import soundfile as sf

GEMINI_TTS_BASE = 'https://generativelanguage.googleapis.com/v1beta/models'
DEFAULT_GEMINI_TTS_MODELS = [
    'gemini-3.8-flash-lite-tts',
    'gemini-3.8-flash-tts',
    'gemini-2.5-flash-preview-tts',
]
DEFAULT_QWEN_URL = 'https://dashscope-intl.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation'
TARGET_SR = 24000
MAX_BATCH_LINES = 12
MAX_BATCH_CHARS = 1500
BATCH_SEP = '\n\n'


def is_daily_quota_429(code, body=''):
    """Return True if an HTTP 429 error body indicates a daily quota limit (case-insensitive)."""
    if int(code) != 429:
        return False
    low = str(body or '').lower()
    return any(tok in low for tok in (
        'per day',
        'perday',
        'per_day',
        'daily',
        'requestsperday',
        'requests_per_day',
    ))


def _kokoro(models_dir, voice, speed):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(models_dir, 'kokoro-v1.0.onnx'),
               os.path.join(models_dir, 'voices-v1.0.bin'))

    def say(text):
        wav, sr = k.create(text, voice=voice, speed=speed, lang='en-us')
        return np.asarray(wav, np.float32), int(sr)

    return say


def _decode_audio_bytes(raw_bytes, default_sr=TARGET_SR):
    """Decode either a WAV/RIFF payload or headerless 16-bit signed little-endian PCM (AUDIO_L16)."""
    if raw_bytes[:4] == b'RIFF':
        wav, sr = sf.read(io.BytesIO(raw_bytes), dtype='float32')
        if wav.ndim > 1:
            wav = wav.mean(axis=1)
        return np.asarray(wav, np.float32), int(sr)
    n = len(raw_bytes) - (len(raw_bytes) % 2)
    pcm = np.frombuffer(raw_bytes[:n], dtype='<i2').astype(np.float32) / 32768.0
    return pcm, int(default_sr)


def _resample_if_needed(wav, sr, target_sr=TARGET_SR):
    wav = np.asarray(wav, np.float32)
    if int(sr) == int(target_sr) or len(wav) == 0:
        return wav
    n_out = max(1, int(round(len(wav) * (float(target_sr) / float(sr)))))
    x_old = np.linspace(0.0, 1.0, len(wav), endpoint=False)
    x_new = np.linspace(0.0, 1.0, n_out, endpoint=False)
    return np.interp(x_new, x_old, wav).astype(np.float32)


def group_batches(texts, batch_sizes=None, max_lines=MAX_BATCH_LINES, max_chars=MAX_BATCH_CHARS):
    """Group narration lines into chapter-aligned batches (~8-10 requests per episode instead of 50+)."""
    texts = list(texts)
    if not texts:
        return []
    groups = []
    if batch_sizes:
        idx = 0
        for sz in batch_sizes:
            sz = max(0, int(sz))
            if sz > 0 and idx < len(texts):
                groups.append(texts[idx:idx + sz])
                idx += sz
        if idx < len(texts):
            groups.append(texts[idx:])
    else:
        groups = [texts]

    batches = []
    for grp in groups:
        cur = []
        cur_chars = 0
        for line in grp:
            ln = str(line)
            if cur and (len(cur) >= max_lines or cur_chars + len(ln) + 2 > max_chars):
                batches.append(cur)
                cur = []
                cur_chars = 0
            cur.append(ln)
            cur_chars += len(ln) + 2
        if cur:
            batches.append(cur)
    return batches


def split_batched_audio(wav, sr, lines):
    """Split one batched TTS waveform back into len(lines) per-line clips using silence valleys.

    Finds low-energy valleys near each line's proportional character boundary so every line keeps
    clean start/end boundaries without clicks or word clipping.
    """
    wav = np.asarray(wav, np.float32)
    n_lines = len(lines)
    if n_lines <= 1 or len(wav) == 0:
        return [wav]

    total_samples = len(wav)
    # Character-weighted expected split points
    weights = [max(4.0, float(len(str(ln).strip())) + 8.0) for ln in lines]
    cum = np.cumsum(weights[:-1]) / float(sum(weights))
    expected = [int(round(frac * total_samples)) for frac in cum]

    # Compute 20ms frame RMS envelope (10ms hop)
    win = max(1, int(0.020 * sr))
    hop = max(1, int(0.010 * sr))
    n_frames = max(1, (total_samples - win) // hop + 1)
    rms = np.empty(n_frames, dtype=np.float32)
    for i in range(n_frames):
        seg = wav[i * hop:i * hop + win]
        rms[i] = float(np.sqrt(np.mean(seg * seg))) if len(seg) else 0.0

    peak = float(np.max(rms)) if len(rms) else 0.0
    sil_thr = max(0.004, peak * 0.05)

    # Identify contiguous silence runs >= 120ms (12 frames)
    valleys = []
    in_sil = False
    s0 = 0
    for i, val in enumerate(rms):
        if val <= sil_thr:
            if not in_sil:
                in_sil = True
                s0 = i
        else:
            if in_sil:
                if i - s0 >= 12:
                    mid = int(((s0 + i) * 0.5) * hop)
                    valleys.append((mid, i - s0))
                in_sil = False
    if in_sil and n_frames - s0 >= 12:
        mid = int(((s0 + n_frames) * 0.5) * hop)
        valleys.append((mid, n_frames - s0))

    min_seg = max(int(0.15 * sr), 1)
    cuts = []
    prev_cut = 0
    for idx_k, exp_pos in enumerate(expected):
        remaining = n_lines - idx_k - 1
        lo = max(prev_cut + min_seg, int(exp_pos - total_samples * 0.16))
        hi = min(total_samples - remaining * min_seg, int(exp_pos + total_samples * 0.16))
        if hi <= lo:
            cut = min(total_samples - remaining * min_seg, max(prev_cut + min_seg, exp_pos))
        else:
            # Prefer a detected silence valley inside [lo, hi] closest to exp_pos (bonus for longer silence)
            cands = [v for v in valleys if lo <= v[0] <= hi]
            if cands:
                cut = min(cands, key=lambda v: abs(v[0] - exp_pos) - v[1] * hop * 0.35)[0]
            else:
                # Fallback: lowest-RMS frame inside [lo, hi]
                f_lo = max(0, lo // hop)
                f_hi = min(n_frames - 1, hi // hop)
                best_f = f_lo + int(np.argmin(rms[f_lo:f_hi + 1])) if f_hi >= f_lo else min(n_frames - 1, exp_pos // hop)
                cut = min(hi, max(lo, best_f * hop))
        cuts.append(int(cut))
        prev_cut = int(cut)

    out = []
    bounds = [0] + cuts + [total_samples]
    for a, b in zip(bounds[:-1], bounds[1:]):
        out.append(wav[a:b].copy())
    return out


def _gemini_tts_once(api_key, model, text, voice, style, timeout=90):
    """Call Gemini v1beta generateContent with AUDIO modality and return (float32_wav, sr)."""
    url = '%s/%s:generateContent' % (GEMINI_TTS_BASE, model)
    is_v38 = '3.8' in model or '3.' in model
    if is_v38:
        part = {'text': text}
        if style:
            part['speech_metadata'] = {'style': style}
        gen_cfg = {
            'responseModalities': ['AUDIO'],
            'responseFormat': {'audio': {'mimeType': 'AUDIO_L16', 'sampleRate': TARGET_SR}},
            'speechConfig': {'voiceConfig': {'voice': voice}},
        }
    else:
        prompt_text = ('Say in a %s tone: %s' % (style, text)) if style else text
        part = {'text': prompt_text}
        gen_cfg = {
            'responseModalities': ['AUDIO'],
            'speechConfig': {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}},
        }

    body = json.dumps({
        'contents': [{'role': 'user', 'parts': [part]}],
        'generationConfig': gen_cfg,
    }).encode('utf-8')

    req = urllib.request.Request(
        url,
        data=body,
        headers={
            'x-goog-api-key': api_key,
            'Content-Type': 'application/json',
        },
        method='POST',
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode('utf-8'))

    cands = data.get('candidates') or []
    if not cands:
        raise RuntimeError('Gemini TTS returned no candidates')
    parts = cands[0].get('content', {}).get('parts') or []
    for p in parts:
        inline = p.get('inlineData') or p.get('inline_data')
        if inline and inline.get('data'):
            raw = base64.b64decode(inline['data'])
            if len(raw) < 64:
                raise RuntimeError('Gemini TTS returned empty audio buffer')
            return _decode_audio_bytes(raw, default_sr=TARGET_SR)
    raise RuntimeError('Gemini TTS response had no inlineData audio')


def _gemini_tts_say(api_key, cfg, _once_fn=None):
    primary = (cfg.get('model') or os.environ.get('GEMINI_TTS_MODEL') or DEFAULT_GEMINI_TTS_MODELS[0]).strip()
    fallbacks = list(cfg.get('fallback_models') or DEFAULT_GEMINI_TTS_MODELS)
    models = [primary] + [m for m in fallbacks if m != primary]
    voice = cfg.get('voice') or 'Puck'
    style = (cfg.get('style') or '').strip()
    active_model = [models[0]]
    exhausted_models = set()
    once_fn = _once_fn or _gemini_tts_once

    def say(text):
        last_err = None
        order = [m for m in ([active_model[0]] + [m for m in models if m != active_model[0]]) if m not in exhausted_models]
        if not order:
            raise RuntimeError('Gemini TTS daily quota exhausted on all configured models')
        for m in order:
            for attempt in range(3):
                try:
                    wav, sr = once_fn(api_key, m, text, voice, style)
                    active_model[0] = m
                    return wav, sr
                except urllib.error.HTTPError as e:
                    code = e.code
                    err_body = ''
                    try:
                        err_body = e.read().decode('utf-8', 'ignore')
                    except Exception:  # noqa: BLE001
                        err_body = str(e)
                    last_err = RuntimeError('Gemini TTS %s HTTP %d: %s' % (m, code, err_body[:160]))
                    if is_daily_quota_429(code, err_body):
                        exhausted_models.add(m)
                        break  # daily quota hit -> skip retries & move to next model immediately
                    if code == 429 or code >= 500:
                        time.sleep(min(8.0, 1.5 * (2 ** attempt)))
                        continue
                    # 400 / 404 -> model unsupported or bad schema; try next model immediately
                    break
                except Exception as e:  # noqa: BLE001
                    last_err = e
                    time.sleep(1.5 * (attempt + 1))
        raise last_err or RuntimeError('Gemini TTS failed on all models')

    return say


def _qwen_once(key, url, model, voice, text, instruction):
    inp = {'text': text, 'voice': voice, 'language_type': 'English'}
    if instruction:
        inp['instructions'] = instruction
    body = json.dumps({'model': model, 'input': inp}).encode()
    req = urllib.request.Request(url, data=body, headers={
        'Authorization': 'Bearer ' + key,
        'Content-Type': 'application/json',
    })
    with urllib.request.urlopen(req, timeout=45) as r:
        res = json.loads(r.read().decode())
    audio = (res.get('output') or {}).get('audio') or {}
    if audio.get('data'):
        raw = base64.b64decode(audio['data'])
    elif audio.get('url'):
        with urllib.request.urlopen(audio['url'], timeout=45) as r:
            raw = r.read()
    else:
        raise RuntimeError(res.get('message') or res.get('code') or 'no audio in response')
    wav, sr = sf.read(io.BytesIO(raw), dtype='float32')
    if wav.ndim > 1:
        wav = wav.mean(axis=1)
    return np.asarray(wav, np.float32), int(sr)


def _qwen(key, cfg):
    url = os.environ.get('QWEN_TTS_URL') or cfg.get('url') or DEFAULT_QWEN_URL
    model = cfg.get('model') or 'qwen-audio-3.1-tts-plus'
    voice = cfg.get('voice') or 'Cherry'
    inst = cfg.get('instruction') or ''

    def say(text):
        last = None
        for attempt in range(4):
            try:
                return _qwen_once(key, url, model, voice, text, inst)
            except urllib.error.HTTPError as e:
                last = RuntimeError('HTTP %d' % e.code)
                if e.code < 500 and e.code != 429:
                    raise last from None
            except Exception as e:  # noqa: BLE001
                last = e
            time.sleep(2 ** attempt)
        raise last

    return say


def synthesise(texts, channel, script, models_dir, kokoro_voice='am_adam', kokoro_speed=1.08, batch_sizes=None):
    """Return ([(wav_float32, sr), ...], engine_label) for every line in texts.

    Tries Gemini Flash TTS (batched per chapter -> ~8-10 requests/episode) or Qwen when configured
    and its API key is present; on any failure falls back to Kokoro for the whole episode so one
    video never mixes voices.
    """
    cfg = dict(channel.get('tts') or {})
    cfg.update(script.get('tts') or {})
    eng = (cfg.get('engine') or 'kokoro').lower()

    if eng == 'gemini':
        api_key = (os.environ.get('GEMINI_API_KEY') or '').strip()
        if api_key:
            model_name = cfg.get('model') or DEFAULT_GEMINI_TTS_MODELS[0]
            voice_name = cfg.get('voice') or 'Puck'
            try:
                say = _gemini_tts_say(api_key, cfg)
                batches = group_batches(texts, batch_sizes=batch_sizes)
                out = []
                for batch in batches:
                    if len(batch) == 1:
                        out.append(say(batch[0]))
                    else:
                        joined = BATCH_SEP.join(batch)
                        wav, sr = say(joined)
                        parts = split_batched_audio(wav, sr, batch)
                        for p in parts:
                            out.append((p, sr))
                if len(out) != len(texts):
                    raise RuntimeError('Batched TTS count mismatch: got %d, expected %d' % (len(out), len(texts)))
                label = 'gemini:%s/%s' % (model_name, voice_name)
                print('TTS: %s (%d lines in %d batched requests)' % (label, len(out), len(batches)), flush=True)
                return out, label
            except Exception as e:  # noqa: BLE001
                print('TTS: Gemini Flash TTS failed (%s) -> falling back to Kokoro for the whole episode' % e, flush=True)
        else:
            print('TTS: GEMINI_API_KEY not set -> falling back to Kokoro', flush=True)

    elif eng == 'qwen':
        key = os.environ.get('DASHSCOPE_API_KEY', '').strip()
        if key:
            try:
                say = _qwen(key, cfg)
                out = [say(t) for t in texts]
                label = 'qwen:%s/%s' % (cfg.get('model', 'qwen-audio-3.1-tts-plus'), cfg.get('voice', 'Cherry'))
                print('TTS: %s (%d lines)' % (label, len(out)), flush=True)
                return out, label
            except Exception as e:  # noqa: BLE001
                print('TTS: Qwen failed (%s) -> falling back to Kokoro for the whole episode' % e, flush=True)
        else:
            print('TTS: DASHSCOPE_API_KEY not set -> using Kokoro', flush=True)

    say = _kokoro(models_dir, kokoro_voice, kokoro_speed)
    out = [say(t) for t in texts]
    label = 'kokoro:%s' % kokoro_voice
    print('TTS: %s (%d lines)' % (label, len(out)), flush=True)
    return out, label


def synth_all(texts, script, models_dir, batch_sizes=None):
    """Convenience wrapper used by engine/make_vo.py -> returns (engine_label, [24kHz float32 wav, ...])."""
    from common import CHANNEL
    voice = script.get('voice', 'af_heart')
    speed = float(script.get('speed', 0.94))
    pairs, label = synthesise(
        texts,
        CHANNEL,
        script,
        models_dir,
        kokoro_voice=voice,
        kokoro_speed=speed,
        batch_sizes=batch_sizes,
    )
    clips = [_resample_if_needed(wav, sr, TARGET_SR) for wav, sr in pairs]
    return label, clips
