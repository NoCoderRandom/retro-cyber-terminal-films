#!/usr/bin/env python3
"""Generate beep and key-click cues for the 2-minute parody video."""

from __future__ import annotations

import math
import random
import wave
from pathlib import Path


RATE = 48_000
DURATION = 120.0
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio_assets/masterhacker_2min_beeps.wav"

CUES = [
    (1.4, 880, 0.045, 0.075),
    (4.8, 660, 0.050, 0.070),
    (11.9, 1320, 0.080, 0.120),
    (16.7, 990, 0.070, 0.110),
    (21.4, 760, 0.060, 0.090),
    (29.5, 1180, 0.060, 0.100),
    (40.8, 880, 0.060, 0.095),
    (52.4, 1560, 0.070, 0.125),
    (55.3, 740, 0.055, 0.085),
    (58.9, 1760, 0.080, 0.135),
    (65.7, 990, 0.065, 0.110),
    (72.2, 1320, 0.070, 0.115),
    (78.8, 1180, 0.065, 0.110),
    (86.6, 1760, 0.085, 0.140),
    (94.2, 990, 0.060, 0.100),
    (103.5, 1320, 0.075, 0.120),
    (113.2, 760, 0.070, 0.100),
    (118.0, 1180, 0.100, 0.130),
]

TYPE_RANGES = [
    (1.0, 18.5, 0.020),
    (22.5, 42.5, 0.018),
    (44.0, 91.0, 0.017),
    (92.5, 111.0, 0.018),
    (112.0, 117.5, 0.016),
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
        overtone = 0.28 * math.sin(2 * math.pi * (freq * 2.01) * i / RATE)
        samples[idx] += (tone + overtone) * amp * envelope(i, count)


def add_click(samples: list[float], start: float, amp: float, rng: random.Random) -> None:
    start_idx = int(start * RATE)
    count = int(0.0045 * RATE)
    for i in range(count):
        idx = start_idx + i
        if idx >= len(samples):
            break
        snap = rng.uniform(-1.0, 1.0) * math.exp(-i / max(1, count * 0.20))
        ping = math.sin(2 * math.pi * 1900 * i / RATE) * math.exp(-i / max(1, count * 0.40))
        samples[idx] += (snap * 0.72 + ping * 0.28) * amp


def main() -> None:
    samples = [0.0] * int(DURATION * RATE)
    for start, freq, length, amp in CUES:
        add_tone(samples, start, freq, length, amp)

    rng = random.Random(1337)
    for start, end, amp in TYPE_RANGES:
        t = start
        while t < end:
            t += rng.uniform(0.045, 0.135)
            add_click(samples, t, amp * rng.uniform(0.55, 1.20), rng)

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
