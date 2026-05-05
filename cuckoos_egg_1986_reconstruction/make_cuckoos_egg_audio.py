#!/usr/bin/env python3
"""Build audio for the 1986 Cuckoo's Egg reconstruction."""

from __future__ import annotations

import argparse
import math
import random
import runpy
import struct
import sys
import wave
from array import array
from pathlib import Path


RATE = 48_000
DURATION = 900.0
ROOT = Path(__file__).resolve().parent
RENDER_SCRIPT = ROOT / "render_cuckoos_egg_1986.py"
OUT_DEFAULT = ROOT / "audio_cuckoos_egg_1986.wav"


def read_mono_wav(path: Path) -> tuple[array, int]:
    with wave.open(str(path), "rb") as handle:
        channels = handle.getnchannels()
        rate = handle.getframerate()
        width = handle.getsampwidth()
        raw = handle.readframes(handle.getnframes())
    if width != 2:
        raise ValueError(f"{path} is not 16-bit PCM")
    values = array("h")
    values.frombytes(raw)
    if sys.byteorder != "little":
        values.byteswap()
    if channels == 1:
        return array("f", (v / 32768.0 for v in values)), rate
    if channels != 2:
        raise ValueError(f"unsupported channel count in {path}: {channels}")
    mono = array("f")
    for idx in range(0, len(values), 2):
        mono.append(((values[idx] + values[idx + 1]) * 0.5) / 32768.0)
    return mono, rate


def write_stereo(samples: array, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    peak = max((abs(v) for v in samples), default=1.0)
    gain = min(7.0, 0.86 / max(peak, 1e-9))
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(RATE)
        for sample in samples:
            value = math.tanh(sample * gain * 1.04) / math.tanh(1.04)
            value = max(-1.0, min(1.0, value))
            i16 = int(value * 32767)
            handle.writeframesraw((i16).to_bytes(2, "little", signed=True) * 2)


def add_tone(samples: array, start: float, length: float, freq: float, amp: float) -> None:
    start_i = int(start * RATE)
    count = int(length * RATE)
    for i in range(count):
        idx = start_i + i
        if idx >= len(samples):
            return
        env = min(1.0, i / max(1, int(0.008 * RATE)))
        env *= min(1.0, (count - i) / max(1, int(0.035 * RATE)))
        samples[idx] += math.sin(2 * math.pi * freq * i / RATE) * amp * env


def add_click(samples: array, start: float, amp: float, rng: random.Random) -> None:
    start_i = int(start * RATE)
    count = int(0.0035 * RATE)
    for i in range(count):
        idx = start_i + i
        if idx >= len(samples):
            return
        env = math.exp(-i / max(1, count * 0.22))
        tone = math.sin(2 * math.pi * rng.uniform(1300, 2600) * i / RATE)
        samples[idx] += (tone * 0.35 + rng.uniform(-0.25, 0.25)) * amp * env


def add_clip(target: array, clip: array, start: float, length: float, gain: float) -> None:
    start_i = int(start * RATE)
    count = min(int(length * RATE), len(clip), len(target) - start_i)
    if count <= 0:
        return
    fade = max(1, int(min(0.12 * RATE, count * 0.18)))
    for i in range(count):
        env = 1.0
        if i < fade:
            env *= i / fade
        elif i > count - fade:
            env *= max(0.0, (count - i) / fade)
        target[start_i + i] += clip[i] * gain * env


def modem_markers() -> list[tuple[float, float, float]]:
    ns = runpy.run_path(str(RENDER_SCRIPT))
    events = ns["build_events"]()
    markers = [(0.2, 4.8, 0.050)]
    for ev in events:
        text = ev.text.strip()
        if text.startswith("ATDT"):
            markers.append((ev.start + 0.10, 6.4, 0.055))
        elif text == "CONNECT 1200":
            markers.append((max(0.0, ev.start - 1.4), 2.4, 0.025))
    return markers


def add_music(samples: array, music_path: Path | None, markers: list[tuple[float, float, float]]) -> None:
    if music_path is None or not music_path.exists():
        return
    music, rate = read_mono_wav(music_path)
    if rate != RATE:
        raise ValueError(f"{music_path} sample rate {rate}, expected {RATE}")
    if not music:
        return
    total = len(samples)
    fade_in = int(28 * RATE)
    fade_out = int(24 * RATE)
    duck_windows = [(s - 0.4, s + length + 0.8) for s, length, _gain in markers]
    duck_windows += [(96, 118), (282, 345), (478, 540), (600, 850)]
    for idx in range(total):
        t = idx / RATE
        level = 0.030
        if idx < fade_in:
            level *= idx / max(1, fade_in)
        if idx > total - fade_out:
            level *= max(0.0, (total - idx) / max(1, fade_out))
        if any(start <= t <= end for start, end in duck_windows):
            level *= 0.48
        samples[idx] += music[idx % len(music)] * level


def add_keyboard(samples: array, rng: random.Random) -> None:
    ns = runpy.run_path(str(RENDER_SCRIPT))
    events = ns["build_events"]()
    for ev in events:
        if ev.mode not in {"typed", "append_typed"} or not ev.text:
            continue
        duration = min(len(ev.text) / max(ev.speed, 1.0), 8.0)
        t = ev.start + rng.uniform(0.01, 0.08)
        while t < ev.start + duration:
            add_click(samples, t, rng.uniform(0.00045, 0.00115), rng)
            t += rng.uniform(0.10, 0.24)


def build_audio(modem_path: Path | None, music_path: Path | None, output: Path) -> None:
    rng = random.Random(1986)
    samples = array("f", [0.0]) * int(DURATION * RATE)
    for idx in range(len(samples)):
        t = idx / RATE
        samples[idx] += math.sin(2 * math.pi * 60 * t) * 0.00055
        samples[idx] += rng.uniform(-0.00038, 0.00038)

    markers = modem_markers()
    add_music(samples, music_path, markers)

    if modem_path and modem_path.exists():
        modem, rate = read_mono_wav(modem_path)
        if rate != RATE:
            raise ValueError(f"{modem_path} sample rate {rate}, expected {RATE}")
        for start, length, gain in markers:
            add_clip(samples, modem, start, length, gain)

    add_keyboard(samples, rng)

    for t in (14.2, 72.0, 206.5, 240.4, 361.0, 420.0, 531.0, 584.0, 662.0, 724.0, 792.0, 862.0):
        add_tone(samples, t, 0.06, 880.0, 0.009)

    write_stereo(samples, output)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modem", type=Path)
    parser.add_argument("--music", type=Path)
    parser.add_argument("--output", type=Path, default=OUT_DEFAULT)
    args = parser.parse_args()
    build_audio(args.modem, args.music, args.output)


if __name__ == "__main__":
    main()
