#!/usr/bin/env python3
"""Generate beep and key-click cues for the 2-minute parody video."""

from __future__ import annotations

import math
import random
import wave
from pathlib import Path


RATE = 48_000
DURATION = 300.0
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio_assets/masterhacker_5min_beeps.wav"

CUES = [
    (3.5, 880, 0.060, 0.070),
    (12.0, 660, 0.055, 0.067),
    (29.8, 1320, 0.088, 0.116),
    (41.8, 990, 0.076, 0.110),
    (53.5, 760, 0.070, 0.086),
    (73.8, 1180, 0.070, 0.094),
    (102.0, 880, 0.070, 0.089),
    (131.0, 1560, 0.078, 0.120),
    (138.3, 740, 0.064, 0.083),
    (147.3, 1760, 0.089, 0.132),
    (164.3, 990, 0.074, 0.107),
    (180.5, 1320, 0.078, 0.112),
    (197.0, 1180, 0.073, 0.107),
    (216.5, 1760, 0.096, 0.136),
    (235.5, 990, 0.070, 0.097),
    (258.8, 1320, 0.083, 0.116),
    (283.0, 760, 0.073, 0.097),
    (290.0, 1180, 0.096, 0.128),
    (295.0, 990, 0.088, 0.118),
]

TYPE_RANGES = [
    (1.0, 20.0, 0.019),
    (23.0, 70.0, 0.018),
    (72.0, 150.0, 0.017),
    (153.0, 230.0, 0.018),
    (232.0, 290.0, 0.017),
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
