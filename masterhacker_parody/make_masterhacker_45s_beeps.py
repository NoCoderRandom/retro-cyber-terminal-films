#!/usr/bin/env python3
"""Generate beep and key-click cues for the 45-second parody video."""

from __future__ import annotations

import math
import random
import wave
from pathlib import Path


RATE = 48_000
DURATION = 45.0
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio_assets/masterhacker_45s_beeps.wav"

CUES = [
    (1.15, 880, 0.045, 0.09),
    (2.45, 660, 0.042, 0.08),
    (5.95, 1320, 0.070, 0.12),
    (8.80, 990, 0.055, 0.11),
    (14.20, 1180, 0.060, 0.11),
    (17.70, 740, 0.050, 0.09),
    (21.95, 1560, 0.070, 0.13),
    (24.80, 880, 0.055, 0.10),
    (27.10, 1760, 0.075, 0.14),
    (31.60, 1180, 0.060, 0.11),
    (35.20, 990, 0.055, 0.11),
    (38.55, 1320, 0.070, 0.13),
    (42.25, 760, 0.060, 0.12),
    (43.80, 1180, 0.085, 0.14),
]

TYPE_RANGES = [
    (1.0, 7.9, 0.025),
    (8.7, 15.9, 0.021),
    (16.3, 32.9, 0.018),
    (33.6, 40.8, 0.021),
    (41.2, 44.1, 0.017),
]


def envelope(pos: int, total: int) -> float:
    attack = max(1, int(total * 0.12))
    release = max(1, int(total * 0.34))
    if pos < attack:
        return pos / attack
    if pos > total - release:
        return max(0.0, (total - pos) / release)
    return 1.0


def add_tone(samples: list[float], start: float, freq: float, length: float, amp: float) -> None:
    start_idx = int(start * RATE)
    count = int(length * RATE)
    for i in range(count):
        idx = start_idx + i
        if idx >= len(samples):
            break
        tone = math.sin(2 * math.pi * freq * i / RATE)
        overtone = 0.32 * math.sin(2 * math.pi * (freq * 2.01) * i / RATE)
        samples[idx] += (tone + overtone) * amp * envelope(i, count)


def add_click(samples: list[float], start: float, amp: float, rng: random.Random) -> None:
    start_idx = int(start * RATE)
    count = int(0.0045 * RATE)
    for i in range(count):
        idx = start_idx + i
        if idx >= len(samples):
            break
        snap = rng.uniform(-1.0, 1.0) * math.exp(-i / max(1, count * 0.22))
        ping = math.sin(2 * math.pi * 2100 * i / RATE) * math.exp(-i / max(1, count * 0.42))
        samples[idx] += (snap * 0.7 + ping * 0.3) * amp


def main() -> None:
    samples = [0.0] * int(DURATION * RATE)
    for start, freq, length, amp in CUES:
        add_tone(samples, start, freq, length, amp)

    rng = random.Random(2600)
    for start, end, amp in TYPE_RANGES:
        t = start
        while t < end:
            t += rng.uniform(0.035, 0.105)
            add_click(samples, t, amp * rng.uniform(0.65, 1.25), rng)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(RATE)
        for sample in samples:
            value = max(-1.0, min(1.0, sample))
            pcm = int(value * 32767)
            handle.writeframesraw(pcm.to_bytes(2, "little", signed=True) * 2)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
