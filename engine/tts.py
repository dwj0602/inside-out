"""Voice engines for make_vo.py (2026 Overhaul: Expressive $0 Gemini Flash TTS + Kokoro fallback).

Supported engines (configured via channel.json or episode script.json "tts" block):
  1. "gemini" (default for Inside Out):
     Uses Gemini 3.8 Flash TTS on v1beta REST API (gemini-3.8-flash-lite-tts, with automatic
     model fallback to gemini-3.8-flash-tts and gemini-2.5-flash-preview-tts) when GEMINI_API_KEY
     is set in the environment. Supports expressive turn-level delivery via speech_metadata.style.
     If GEMINI_API_KEY is unset or any Gemini TTS call fails after retries (e.g. rate limit),
     the WHOLE episode gracefully falls back to local Kokoro TTS so one video never mixes voices.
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


def _kokoro(models_dir, voice, speed):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(models_dir, 'kokoro-v1.0.onnx'),
               os.path.join(models_dir, 'voices-v1.0.bin'))

    def say(text):
        wav, sr = k.create(text, voice=voice, speed=speed, lang='en-us')
        return np.asarray(wav, np.float32), int(sr)

    return say


def _decode_audio_bytes(raw_bytes, default_sr=24000):
    """Decode either a WAV/RIFF payload or headerless 16-bit signed little-endian PCM (AUDIO_L16)."""
    if raw_bytes[:4] == b'RIFF':
        wav, sr = sf.read(io.BytesIO(raw_bytes), dtype='float32')
        if wav.ndim > 1:
            wav = wav.mean(axis=1)
        return np.asarray(wav, np.float32), int(sr)
    # Headerless 16-bit signed PCM (AUDIO_L16)
    n = len(raw_bytes) - (len(raw_bytes) % 2)
    pcm = np.frombuffer(raw_bytes[:n], dtype='<i2').astype(np.float32) / 32768.0
    return pcm, int(default_sr)


def _gemini_tts_once(api_key, model, text, voice, style, timeout=60):
    """Call Gemini v1beta generateContent with AUDIO modality and return (float32_wav, sr)."""
    url = '%s/%s:generateContent' % (GEMINI_TTS_BASE, model)
    is_v38 = '3.8' in model or '3.' in model
    if is_v38:
        part = {'text': text}
        if style:
            part['speech_metadata'] = {'style': style}
        gen_cfg = {
            'responseModalities': ['AUDIO'],
            'responseFormat': {'audio': {'mimeType': 'AUDIO_L16', 'sampleRate': 24000}},
            'speechConfig': {'voiceConfig': {'voice': voice}},
        }
    else:
        # Gemini 2.5 preview TTS uses prebuiltVoiceConfig + style prompt prefix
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
            return _decode_audio_bytes(raw, default_sr=24000)
    raise RuntimeError('Gemini TTS response had no inlineData audio')


def _gemini_tts_say(api_key, cfg):
    primary = (cfg.get('model') or os.environ.get('GEMINI_TTS_MODEL') or DEFAULT_GEMINI_TTS_MODELS[0]).strip()
    fallbacks = list(cfg.get('fallback_models') or DEFAULT_GEMINI_TTS_MODELS)
    models = [primary] + [m for m in fallbacks if m != primary]
    voice = cfg.get('voice') or 'Puck'
    style = (cfg.get('style') or '').strip()
    active_model = [models[0]]

    def say(text):
        last_err = None
        # Try the currently working model first, then remaining models
        order = [active_model[0]] + [m for m in models if m != active_model[0]]
        for m in order:
            for attempt in range(3):
                try:
                    wav, sr = _gemini_tts_once(api_key, m, text, voice, style)
                    active_model[0] = m
                    return wav, sr
                except urllib.error.HTTPError as e:
                    code = e.code
                    last_err = RuntimeError('Gemini TTS %s HTTP %d' % (m, code))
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


def synthesise(texts, channel, script, models_dir, kokoro_voice='am_adam', kokoro_speed=1.08):
    """Return ([(wav_float32, sr), ...], engine_label) for every line in texts.

    Tries Gemini Flash TTS (or Qwen if configured) when configured and its API key is present;
    on any failure falls back to Kokoro for the whole episode so one video never mixes voices.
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
                out = [say(t) for t in texts]
                label = 'gemini:%s/%s' % (model_name, voice_name)
                print('TTS: %s (%d lines)' % (label, len(out)), flush=True)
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
