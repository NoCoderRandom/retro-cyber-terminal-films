#!/usr/bin/env python3
"""Create sparse terminal beep cues for the long 300 baud video."""

from __future__ import annotations

import math
import wave
from pathlib import Path


RATE = 48_000
DURATION = 290.0
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audio_assets/terminal_beeps.wav"

# Sparse cues only. The video should not turn into a beep barrage.
CUES = [
    (11.9, 880, 0.055, 0.16),
    (13.4, 660, 0.050, 0.13),
    (16.8, 880, 0.055, 0.14),
    (21.6, 1320, 0.070, 0.16),
    (32.4, 990, 0.055, 0.10),
    (55.0, 740, 0.060, 0.11),
    (73.8, 990, 0.060, 0.12),
    (100.8, 1180, 0.070, 0.14),
    (142.6, 880, 0.060, 0.11),
    (156.8, 1180, 0.065, 0.13),
    (205.2, 990, 0.055, 0.10),
    (249.1, 760, 0.060, 0.11),
    (278.8, 1180, 0.070, 0.13),
]


def envelope(pos: int, total: int) -> float:
    attack = max(1, int(total * 0.12))
    release = max(1, int(total * 0.28))
    if pos < attack:
        return pos / attack
    if pos > total - release:
        return max(0.0, (total - pos) / release)
    return 1.0


def main() -> None:
    samples = [0.0] * int(DURATION * RATE)
    for start, freq, length, amp in CUES:
        start_idx = int(start * RATE)
        count = int(length * RATE)
        for i in range(count):
            idx = start_idx + i
            if idx >= len(samples):
                break
            tone = math.sin(2 * math.pi * freq * i / RATE)
            click = 0.35 * math.sin(2 * math.pi * (freq * 2.01) * i / RATE)
            samples[idx] += (tone + click) * amp * envelope(i, count)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(RATE)
        for sample in samples:
            value = max(-1.0, min(1.0, sample))
            pcm = int(value * 32767)
            handle.writeframesraw(pcm.to_bytes(2, "little", signed=True) * 2)


if __name__ == "__main__":
    main()
