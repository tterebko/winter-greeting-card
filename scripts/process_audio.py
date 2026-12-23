#!/usr/bin/env python3
"""
Master and trim raw source audio effects into lightweight, frame-accurate runtime MP3s:
  1. data/audio/forest-night.mp3  (11.00s wide-stereo Act I summer forest night ambience, 100% level)
  2. data/audio/wing-flap.mp3     (0.29s zero-latency wingstroke Foley, calibrated for 100% level)
  3. data/audio/neon-ignition.mp3 (1.38s two-blink cold-gas breakdown + "Uuuuu" catch, 100% level)
  4. data/audio/neon-hum.mp3      (12.00s warm low-passed transformer hum for 0ms-gap loop at 65% level)
"""

import math
import os
import struct
import subprocess
import tempfile
import wave
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT_DIR / "data" / "audio"
SAMPLE_RATE = 44100


def decode_mono_float(mp3_path: Path, rate: int = SAMPLE_RATE) -> list[float]:
    """Decode an MP3 file via GStreamer into normalized [-1.0, 1.0] mono float samples."""
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        subprocess.run(
            [
                "gst-launch-1.0",
                "-q",
                "filesrc",
                f"location={mp3_path}",
                "!",
                "mpegaudioparse",
                "!",
                "mpg123audiodec",
                "!",
                "audioconvert",
                "!",
                "audioresample",
                "!",
                f"audio/x-raw,format=S16LE,channels=1,rate={rate}",
                "!",
                "wavenc",
                "!",
                "filesink",
                f"location={wav_path}",
            ],
            check=True,
        )
        with wave.open(wav_path, "rb") as wf:
            n = wf.getnframes()
            raw = wf.readframes(n)
        ints = struct.unpack(f"<{n}h", raw)
        return [s / 32768.0 for s in ints]
    finally:
        if os.path.exists(wav_path):
            os.unlink(wav_path)


def encode_mp3(samples: list[float], out_path: Path, bitrate_kbps: int = 128) -> None:
    """Encode normalized [-1.0, 1.0] mono float samples to CBR MP3 via LAME in GStreamer."""
    clamped = [max(-0.98, min(0.98, s)) for s in samples]
    pcm = struct.pack(f"<{len(clamped)}h", *(round(s * 32767.0) for s in clamped))
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        with wave.open(wav_path, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(SAMPLE_RATE)
            wf.writeframes(pcm)
        subprocess.run(
            [
                "gst-launch-1.0",
                "-q",
                "filesrc",
                f"location={wav_path}",
                "!",
                "wavparse",
                "!",
                "audioconvert",
                "!",
                "lamemp3enc",
                "target=bitrate",
                f"bitrate={bitrate_kbps}",
                "cbr=true",
                "!",
                "mpegaudioparse",
                "!",
                "filesink",
                f"location={out_path}",
            ],
            check=True,
        )
    finally:
        if os.path.exists(wav_path):
            os.unlink(wav_path)


def apply_cosine_fades(buf: list[float], fade_in_sec: float, fade_out_sec: float) -> list[float]:
    """Apply smooth raised-cosine fade-in and fade-out to prevent clicks."""
    out = list(buf)
    n = len(out)
    n_in = min(n, round(fade_in_sec * SAMPLE_RATE))
    n_out = min(n, round(fade_out_sec * SAMPLE_RATE))
    for i in range(n_in):
        w = 0.5 * (1.0 - math.cos(math.pi * (i / max(1, n_in))))
        out[i] *= w
    for i in range(n_out):
        w = 0.5 * (1.0 - math.cos(math.pi * (i / max(1, n_out))))
        out[n - 1 - i] *= w
    return out


def normalize_peak(buf: list[float], target_peak: float) -> list[float]:
    """Scale samples so maximum absolute peak equals target_peak."""
    pk = max((abs(x) for x in buf), default=1e-6)
    gain = target_peak / max(1e-6, pk)
    return [x * gain for x in buf]


def one_pole_lowpass(buf: list[float], cutoff_hz: float) -> list[float]:
    """Single-pole low-pass filter stage."""
    rc = 1.0 / (2.0 * math.pi * cutoff_hz)
    dt = 1.0 / SAMPLE_RATE
    alpha = dt / (rc + dt)
    out = []
    y = 0.0
    for x in buf:
        y = y + alpha * (x - y)
        out.append(y)
    return out


def multi_pole_lowpass(buf: list[float], cutoff_hz: float, stages: int = 3) -> list[float]:
    """Cascaded gentle low-pass filter removing irritating upper-mid buzz without phase ringing."""
    out = list(buf)
    for _ in range(stages):
        out = one_pole_lowpass(out, cutoff_hz)
    return out


def build_warm_hum_texture(raw_hum_slice: list[float], target_len: int) -> list[float]:
    """
    Shape raw neon recording into a warm, non-fatiguing magnetic ballast purr ("uuuuu"):
      - Removes the harsh 400 Hz & 1-4 kHz nasal buzz from raw recording via 3-stage 220 Hz low-pass
      - Blends subtle phase-locked 100 Hz (core magnetostriction) + 50 Hz & 150 Hz warm transformer harmonics
    """
    # Filter raw recording down to warm organic low-frequency air (<220 Hz)
    filtered = multi_pole_lowpass(raw_hum_slice, 215.0, stages=3)
    # Remove any DC offset
    mean_dc = sum(filtered) / max(1, len(filtered))
    filtered = [x - mean_dc for x in filtered]
    filtered = normalize_peak(filtered, 1.0)

    # Tile organic filtered bed seamlessly across target_len using 1.2s equal-power crossfades
    seg_len = len(filtered)
    xfade = int(1.20 * SAMPLE_RATE)
    stride = seg_len - xfade
    bed = [0.0] * target_len
    pos = 0
    first = True
    while pos < target_len:
        for i in range(seg_len):
            dst = pos + i
            if dst >= target_len:
                break
            val = filtered[i]
            if not first and i < xfade:
                theta = (i / xfade) * (math.pi * 0.5)
                bed[dst] = bed[dst] * math.cos(theta) + val * math.sin(theta)
            else:
                bed[dst] = val
        pos += stride
        first = False

    # Enforce seamless wrap between end and start as well (for exact periodicity)
    for i in range(min(xfade, target_len // 4)):
        theta = (i / xfade) * (math.pi * 0.5)
        tail_val = bed[target_len - xfade + i]
        bed[i] = bed[i] * math.sin(theta) + tail_val * math.cos(theta)

    # Blend warm magnetic ballast core (50 Hz fundamental + 100 Hz core hum + gentle 150 Hz warmth)
    # 50 Hz has exact integer cycles in any multiple of 0.02s (12.00s = 600 exact cycles!)
    out = [0.0] * target_len
    two_pi = 2.0 * math.pi
    for n in range(target_len):
        t = n / SAMPLE_RATE
        # Subtle slow thermal breathing (exact 1 cycle per 12.00s -> 100% periodic!)
        breath = 1.0 + 0.04 * math.sin(two_pi * t / 12.0)
        magnetic = (
            0.30 * math.sin(two_pi * 50.0 * t)
            + 0.52 * math.sin(two_pi * 100.0 * t + 0.4)
            + 0.14 * math.sin(two_pi * 150.0 * t + 1.1)
            + 0.04 * math.sin(two_pi * 200.0 * t + 0.7)
        ) * breath
        out[n] = 0.54 * bed[n] + 0.46 * magnetic

    return out


def build_wing_flap() -> None:
    src = decode_mono_float(AUDIO_DIR / "freesound_community-wing-flap-1-6434.mp3")
    # Extract crisp active wingstroke [0.155s .. 0.445s], calibrated as 100% reference level
    s0 = int(0.155 * SAMPLE_RATE)
    s1 = int(0.445 * SAMPLE_RATE)
    clip = apply_cosine_fades(src[s0:s1], 0.010, 0.055)
    clip = normalize_peak(clip, 0.68)
    out = AUDIO_DIR / "wing-flap.mp3"
    encode_mp3(clip, out, bitrate_kbps=128)
    print(f"Wrote {out.name}: {len(clip) / SAMPLE_RATE:.3f}s, {out.stat().st_size} bytes")


def build_neon_ignition(warm_hum_ref: list[float]) -> None:
    src = decode_mono_float(
        AUDIO_DIR / "freesound_community-033830_fxlm-neon-lights-flicker-bathroomwav-75200.mp3"
    )
    # Exact physical sync with computeNeonIgnition(sec) starting at IGNITE_START = 15.21s:
    #   Phase 1 — Cold-gas stroboscopic breakdown (hard cuts to 0% between strikes!):
    #     - dt = 0.000 .. 0.078s: Blink 1 (120% overexposure flash)
    #     - dt = 0.078 .. 0.195s: Hard 0% dead gap 1 (pure silence)
    #     - dt = 0.195 .. 0.285s: Blink 2 (120% overexposure flash)
    #     - dt = 0.285 .. 0.375s: Hard 0% dead gap 2 (pure silence)
    #   Phase 2 — Arc stabilization "Uuuuu" (dt = 0.375 .. 1.375s, 70% -> 100%):
    #     - dt = 0.375s: Arc catch + warm magnetic "Uuuuu" transformer swell handing off to neon-hum.mp3
    total_n = int(1.380 * SAMPLE_RATE)
    timeline = [0.0] * total_n

    def paste_strike(src_start_s: float, dur_s: float, dst_start_s: float, peak: float, fi: float, fo: float):
        a0 = int(src_start_s * SAMPLE_RATE)
        n_seg = int(dur_s * SAMPLE_RATE)
        seg = multi_pole_lowpass(src[a0 : a0 + n_seg], 5200.0, stages=1)
        seg = apply_cosine_fades(seg, fi, fo)
        seg = normalize_peak(seg, peak)
        d0 = int(dst_start_s * SAMPLE_RATE)
        for i, val in enumerate(seg):
            if 0 <= d0 + i < total_n:
                timeline[d0 + i] += val

    # Two sharp, crisp cold-gas stroboscopic strikes (100% reference level matching wingbeats!)
    paste_strike(0.998, 0.080, 0.000, 0.64, 0.003, 0.010)  # Blink 1 -> sharp cut to 0 at 0.080s
    paste_strike(1.620, 0.092, 0.195, 0.70, 0.003, 0.010)  # Blink 2 -> sharp cut to 0 at 0.287s

    # Phase 2 catch at dt = 0.375s: soft plasma arc catch + warm "Uuuuu" stabilization swell
    paste_strike(3.998, 0.150, 0.375, 0.38, 0.004, 0.090)
    d_catch = int(0.375 * SAMPLE_RATE)
    swell_n = total_n - d_catch
    for i in range(swell_n):
        u = i / max(1, swell_n)
        # Rises smoothly like a warming ballast transformer ("Uuuuu"), fading out as neon-hum.mp3 takes over
        env_in = 1.0 - math.exp(-u * 9.0)
        env_out = math.cos(max(0.0, (u - 0.35) / 0.65) * math.pi * 0.5) if u > 0.35 else 1.0
        timeline[d_catch + i] += warm_hum_ref[i % len(warm_hum_ref)] * 0.85 * env_in * env_out

    timeline = normalize_peak(timeline, 0.68)
    out = AUDIO_DIR / "neon-ignition.mp3"
    encode_mp3(timeline, out, bitrate_kbps=128)
    print(f"Wrote {out.name}: {len(timeline) / SAMPLE_RATE:.3f}s, {out.stat().st_size} bytes")


def build_neon_hum() -> list[float]:
    src = decode_mono_float(AUDIO_DIR / "alex_jauk-neon-noise-271122.mp3")
    # Uniform steady section [4.30s .. 11.70s]
    raw = src[int(4.30 * SAMPLE_RATE) : int(11.70 * SAMPLE_RATE)]

    # Build 12.00s warm low-passed ballast hum (eliminating harsh 400Hz+ irritation)
    loop_n = int(12.00 * SAMPLE_RATE)
    warm_loop = build_warm_hum_texture(raw, loop_n)

    # Calibrate peak so that when played at 65% of masterVolume (0.65 * masterVolume),
    # its perceived warm loudness sits cleanly at 65% relative to 100% wings & 100% ignition blinks
    warm_loop = normalize_peak(warm_loop, 0.22)
    out = AUDIO_DIR / "neon-hum.mp3"
    encode_mp3(warm_loop, out, bitrate_kbps=128)
    print(f"Wrote {out.name}: {len(warm_loop) / SAMPLE_RATE:.3f}s, {out.stat().st_size} bytes")
    return warm_loop


def encode_stereo_mp3(left: list[float], right: list[float], out_path: Path, bitrate_kbps: int = 128) -> None:
    """Encode normalized [-1.0, 1.0] stereo float channels to CBR MP3 via LAME in GStreamer."""
    n = min(len(left), len(right))
    interleaved = [0] * (n * 2)
    for i in range(n):
        interleaved[2 * i] = round(max(-0.98, min(0.98, left[i])) * 32767.0)
        interleaved[2 * i + 1] = round(max(-0.98, min(0.98, right[i])) * 32767.0)
    pcm = struct.pack(f"<{n * 2}h", *interleaved)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        with wave.open(wav_path, "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SAMPLE_RATE)
            wf.writeframes(pcm)
        subprocess.run(
            [
                "gst-launch-1.0",
                "-q",
                "filesrc",
                f"location={wav_path}",
                "!",
                "wavparse",
                "!",
                "audioconvert",
                "!",
                "lamemp3enc",
                "target=bitrate",
                f"bitrate={bitrate_kbps}",
                "cbr=true",
                "!",
                "mpegaudioparse",
                "!",
                "filesink",
                f"location={out_path}",
            ],
            check=True,
        )
    finally:
        if os.path.exists(wav_path):
            os.unlink(wav_path)


def decode_stereo_float(mp3_path: Path, rate: int = SAMPLE_RATE) -> tuple[list[float], list[float]]:
    """Decode a stereo MP3 file via GStreamer into normalized [-1.0, 1.0] (left, right) float lists."""
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        subprocess.run(
            [
                "gst-launch-1.0",
                "-q",
                "filesrc",
                f"location={mp3_path}",
                "!",
                "mpegaudioparse",
                "!",
                "mpg123audiodec",
                "!",
                "audioconvert",
                "!",
                "audioresample",
                "!",
                f"audio/x-raw,format=S16LE,channels=2,rate={rate}",
                "!",
                "wavenc",
                "!",
                "filesink",
                f"location={wav_path}",
            ],
            check=True,
        )
        with wave.open(wav_path, "rb") as wf:
            n = wf.getnframes()
            raw = wf.readframes(n)
        ints = struct.unpack(f"<{n * 2}h", raw)
        left = [ints[2 * i] / 32768.0 for i in range(n)]
        right = [ints[2 * i + 1] / 32768.0 for i in range(n)]
        return left, right
    finally:
        if os.path.exists(wav_path):
            os.unlink(wav_path)


def build_forest_night() -> None:
    """
    Trim and master Act I opening night forest soundscape [5.35s .. 16.35s] -> 11.00s clip:
      - Cuts the quiet 5.35s intro so rich forest life begins immediately at frame 0 (t = 0.000),
        aligning the expressive 950 Hz owl/nightbird call right around bird takeoff (7.4-8.2s)
      - Preserves wide-stereo spatial imaging with a velvet-quiet -39 dBFS background floor (zero hiss)
      - Runtime engine holds 100% of masterVolume up to bird takeoff (7.83s, actT = 0.540),
        then fades smoothly from 100% down to 0% and stops at winter transition start (10.61s, actT = 0.732)
    """
    left, right = decode_stereo_float(AUDIO_DIR / "36301272-night-forest-soundscape-158701.mp3")
    s0 = int(5.350 * SAMPLE_RATE)
    s1 = s0 + int(11.000 * SAMPLE_RATE)
    clip_l = apply_cosine_fades(left[s0:s1], 0.055, 0.250)
    clip_r = apply_cosine_fades(right[s0:s1], 0.055, 0.250)
    stereo_peak = max(
        max((abs(x) for x in clip_l), default=1e-6),
        max((abs(x) for x in clip_r), default=1e-6),
    )
    # Gentle ~2.35x gain brings calls to 0.52 peak while keeping quiet night air at -39 dBFS (zero hiss)
    gain = 0.52 / max(1e-6, stereo_peak)
    clip_l = [x * gain for x in clip_l]
    clip_r = [x * gain for x in clip_r]
    out = AUDIO_DIR / "forest-night.mp3"
    encode_stereo_mp3(clip_l, clip_r, out, bitrate_kbps=128)
    print(f"Wrote {out.name}: {len(clip_l) / SAMPLE_RATE:.3f}s, {out.stat().st_size} bytes")


if __name__ == "__main__":
    build_forest_night()
    build_wing_flap()
    hum_ref = build_neon_hum()
    build_neon_ignition(hum_ref)
