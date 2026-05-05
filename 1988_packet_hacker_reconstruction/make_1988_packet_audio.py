#!/usr/bin/env python3
"""Build audio for the 1988 terminal reconstruction."""

from __future__ import annotations

import argparse
import math
import random
import runpy
import struct
import wave
from pathlib import Path


RATE = 48_000
DURATION = 330.0
ROOT = Path(__file__).resolve().parent
RENDER_SCRIPT = ROOT / "render_1988_packet_hacker.py"
OUT_DEFAULT = ROOT / "audio_1988_packet_hacker.wav"


def read_mono_wav(path: Path) -> tuple[list[float], int]:
    with wave.open(str(path), "rb") as handle:
        channels = handle.getnchannels()
        rate = handle.getframerate()
        sample_width = handle.getsampwidth()
        raw = handle.readframes(handle.getnframes())

    if sample_width != 2:
        raise ValueError(f"{path} is not 16-bit PCM")

    values = struct.unpack("<" + "h" * (len(raw) // 2), raw)
    floats = [v / 32768.0 for v in values]

    if channels == 1:
        return floats, rate
    if channels != 2:
        raise ValueError(f"unsupported channel count in {path}: {channels}")

    mono: list[float] = []
    for idx in range(0, len(floats), 2):
        mono.append((floats[idx] + floats[idx + 1]) * 0.5)
    return mono, rate


def write_stereo_wav(samples: list[float], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = max((abs(v) for v in samples), default=1.0)
    gain = min(7.5, 0.88 / max(peak, 1e-9))

    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(RATE)
        for sample in samples:
            value = math.tanh(sample * gain * 1.05) / math.tanh(1.05)
            value = max(-1.0, min(1.0, value))
            i16 = int(value * 32767)
            handle.writeframesraw((i16).to_bytes(2, "little", signed=True) * 2)


def add_tone(samples: list[float], start: float, length: float, freq: float, amp: float) -> None:
    start_i = int(start * RATE)
    count = int(length * RATE)
    for i in range(count):
        idx = start_i + i
        if idx >= len(samples):
            return
        env = min(1.0, i / max(1, int(0.01 * RATE)))
        env *= min(1.0, (count - i) / max(1, int(0.04 * RATE)))
        samples[idx] += math.sin(2 * math.pi * freq * i / RATE) * amp * env


def add_click(samples: list[float], start: float, amp: float, rng: random.Random) -> None:
    start_i = int(start * RATE)
    count = int(0.004 * RATE)
    for i in range(count):
        idx = start_i + i
        if idx >= len(samples):
            return
        env = math.exp(-i / max(1, count * 0.24))
        noise = rng.uniform(-1.0, 1.0) * 0.35
        tone = math.sin(2 * math.pi * rng.uniform(1500, 2600) * i / RATE) * 0.45
        samples[idx] += (noise + tone) * amp * env


def add_clip(target: list[float], clip: list[float], start: float, length: float, gain: float) -> None:
    start_i = int(start * RATE)
    max_n = min(int(length * RATE), len(clip), len(target) - start_i)
    if max_n <= 0:
        return
    fade = max(1, int(min(0.09 * RATE, max_n * 0.18)))
    for i in range(max_n):
        env = 1.0
        if i < fade:
            env *= i / fade
        elif i > max_n - fade:
            env *= max(0.0, (max_n - i) / fade)
        target[start_i + i] += clip[i] * gain * env


def add_music(
    samples: list[float],
    music_path: Path | None,
    markers: list[tuple[float, float, float]],
) -> None:
    if music_path is None or not music_path.exists():
        return
    music, rate = read_mono_wav(music_path)
    if rate != RATE:
        raise ValueError(f"{music_path} sample rate {rate}, expected {RATE}")
    if not music:
        return

    fade_in = int(18.0 * RATE)
    fade_out = int(18.0 * RATE)
    total = len(samples)
    duck_windows = sorted((s - 0.4, s + length + 0.8) for s, length, _gain in markers)
    duck_index = 0

    for idx in range(total):
        t = idx / RATE
        level = 0.034
        if idx < fade_in:
            level *= idx / max(1, fade_in)
        if idx > total - fade_out:
            level *= max(0.0, (total - idx) / max(1, fade_out))
        while duck_index < len(duck_windows) and duck_windows[duck_index][1] < t:
            duck_index += 1
        if duck_index < len(duck_windows) and duck_windows[duck_index][0] <= t <= duck_windows[duck_index][1]:
            level *= 0.42
        samples[idx] += music[idx % len(music)] * level


def modem_markers() -> list[tuple[float, float, float]]:
    ns = runpy.run_path(str(RENDER_SCRIPT))
    events = ns["build_events"]()
    markers: list[tuple[float, float, float]] = [(0.15, 5.8, 0.080)]

    for ev in events:
        text = ev.text.strip()
        if text.startswith("ATDT"):
            length = 5.2
            gain = 0.045
            if "5550108" in text:
                length = 6.2
                gain = 0.058
            elif "5550188" in text:
                length = 4.6
                gain = 0.038
            elif "5550196" in text:
                length = 6.0
                gain = 0.050
            markers.append((ev.start + 0.05, length, gain))
        elif "CARRIER" in text and "555-" in text:
            markers.append((ev.start + 0.08, 1.7, 0.026))

    return markers


def add_keyboard(samples: list[float], rng: random.Random) -> None:
    ns = runpy.run_path(str(RENDER_SCRIPT))
    events = ns["build_events"]()

    for ev in events:
        if ev.mode not in {"typed", "append_typed"} or not ev.text:
            continue
        duration = min(len(ev.text) / max(ev.speed, 1.0), 6.0)
        t = ev.start + rng.uniform(0.02, 0.08)
        while t < ev.start + duration:
            add_click(samples, t, rng.uniform(0.00045, 0.00125), rng)
            t += rng.uniform(0.12, 0.27)


def build_audio(modem_path: Path | None, music_path: Path | None, out: Path) -> None:
    rng = random.Random(1988)
    samples = [0.0] * int(DURATION * RATE)

    # Quiet room/electronics bed.
    for idx in range(len(samples)):
        t = idx / RATE
        hum = math.sin(2 * math.pi * 60 * t) * 0.0007
        hiss = rng.uniform(-0.00045, 0.00045)
        samples[idx] += hum + hiss

    markers = modem_markers()
    add_music(samples, music_path, markers)

    if modem_path is not None and modem_path.exists():
        modem, rate = read_mono_wav(modem_path)
        if rate != RATE:
            raise ValueError(f"{modem_path} sample rate {rate}, expected {RATE}")
        for start, length, gain in markers:
            add_clip(samples, modem, start, length, gain)

    add_keyboard(samples, rng)

    # Sparse PC speaker-style confirmations, not a constant rhythm.
    for t in (6.2, 47.4, 89.0, 160.0, 243.8, 302.0):
        add_tone(samples, t, 0.055, 880.0, 0.010)

    write_stereo_wav(samples, out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modem", type=Path)
    parser.add_argument("--music", type=Path)
    parser.add_argument("--output", type=Path, default=OUT_DEFAULT)
    args = parser.parse_args()
    build_audio(args.modem, args.music, args.output)


if __name__ == "__main__":
    main()
