#!/usr/bin/env python3
"""Build a mixed audio track for the 1983 terminal parody."""

from __future__ import annotations

import argparse
import math
import random
import runpy
import struct
import wave
from pathlib import Path


RATE = 48_000
DURATION = 300.0
ROOT = Path(__file__).resolve().parent
OUT_DEFAULT = ROOT / "audio_1983_war_dialer.wav"
RENDER_SCRIPT = ROOT / "render_retro_dialer_1983.py"


def read_mono_wav(path: Path) -> tuple[list[float], int]:
    with wave.open(str(path), "rb") as handle:
        channels = handle.getnchannels()
        rate = handle.getframerate()
        sample_width = handle.getsampwidth()
        raw = handle.readframes(handle.getnframes())
        frames = handle.getnframes()

    if sample_width != 2:
        raise ValueError("Only 16-bit PCM WAV input is supported.")
    samples = struct.unpack("<" + "h" * (len(raw) // 2), raw)
    samples = [v / 32768.0 for v in samples]

    if channels == 1:
        return samples, rate

    if channels != 2:
        raise ValueError(f"Unsupported channel count: {channels}")

    mono = []
    for i in range(0, len(samples), 2):
        mono.append((samples[i] + samples[i + 1]) * 0.5)
    return mono, rate


def write_mono_wav(samples: list[float], out: Path, rate: int) -> None:
    peak = max((abs(v) for v in samples), default=1.0)
    gain = min(2.6, 0.92 / max(peak, 1e-12))
    out.parent.mkdir(parents=True, exist_ok=True)

    with wave.open(str(out), "wb") as fh:
        fh.setnchannels(2)
        fh.setsampwidth(2)
        fh.setframerate(rate)
        for sample in samples:
            value = math.tanh(sample * gain * 1.08) / math.tanh(1.08)
            value = max(-1.0, min(1.0, value))
            i16 = int(value * 32767)
            fh.writeframesraw((i16).to_bytes(2, "little", signed=True) * 2)


def add_tone(samples: list[float], start: float, length: float, freq: float, amp: float, shape: str = "sine") -> None:
    if length <= 0:
        return
    start_idx = int(start * RATE)
    count = int(length * RATE)
    for i in range(count):
        idx = start_idx + i
        if idx >= len(samples):
            return
        t = i / RATE
        p = 2.0 * math.pi * freq * t
        if shape == "square":
            wave_v = 1.0 if math.sin(p) >= 0 else -1.0
        elif shape == "saw":
            wave_v = ((p / math.pi) % 2.0) - 1.0
        else:
            wave_v = math.sin(p)
        samples[idx] += wave_v * amp * (0.85 + 0.15 * math.sin(2.0 * math.pi * 0.25 * t))


def add_noise(samples: list[float], start: float, length: float, amp: float, rng: random.Random) -> None:
    if length <= 0:
        return
    start_idx = int(start * RATE)
    count = int(length * RATE)
    for i in range(count):
        idx = start_idx + i
        if idx >= len(samples):
            return
        samples[idx] += rng.uniform(-amp, amp) * (0.92 + 0.08 * math.sin(i * 0.00031))


def add_click(samples: list[float], start: float, amp: float, rng: random.Random) -> None:
    start_idx = int(start * RATE)
    count = max(1, int(0.0048 * RATE))
    for i in range(count):
        idx = start_idx + i
        if idx >= len(samples):
            return
        env = math.exp(-i / max(1, count * 0.25))
        click = (math.sin(2 * math.pi * 1900 * i / RATE) * 0.45 + rng.uniform(-1.0, 1.0) * 0.3)
        samples[idx] += click * amp * env


def add_clip(
    target: list[float],
    clip: list[float],
    start_s: float,
    gain: float,
    max_duration: float,
) -> None:
    if max_duration <= 0.0:
        return
    start = int(start_s * RATE)
    clip_frames = int(max_duration * RATE)
    clip_frames = min(len(clip), clip_frames)
    if start >= len(target) or clip_frames <= 0:
        return
    n_frames = min(clip_frames, len(target) - start)
    fade = max(1, int(min(0.06 * RATE, n_frames * 0.2)))

    for i in range(n_frames):
        env = 1.0
        if i < fade:
            env *= i / fade
        elif i > n_frames - fade:
            env *= max(0.0, (n_frames - i) / fade)
        target[start + i] += clip[i] * gain * env


def base_modem_bed(samples: list[float]) -> None:
    return


def add_music_layer(
    samples: list[float],
    music_file: Path,
    level: float,
    start_at: float = 4.5,
    source_offset: float = 0.0,
    stop_at: float | None = None,
    fade_in_s: float = 7.5,
    fade_out_s: float = 10.0,
    modem_marks: list[tuple[float, float, float]] | None = None,
) -> None:
    if not music_file.exists():
        return
    music, rate = read_mono_wav(music_file)
    if rate != RATE:
        raise ValueError(f"Music sample rate is {rate}, expected {RATE}")
    if len(music) == 0:
        return

    marks = sorted(modem_marks or [], key=lambda m: m[0])
    start_idx = int(start_at * RATE)
    if start_idx >= len(samples):
        return

    source_idx = int(source_offset * RATE)
    fade_in = int(fade_in_s * RATE)
    fade_out = int(fade_out_s * RATE)
    end_idx = min(len(samples), int(stop_at * RATE)) if stop_at is not None else len(samples)

    for i in range(start_idx, end_idx):
        t = i / RATE
        volume = level
        local = i - start_idx
        if local < fade_in:
            volume *= local / max(1, fade_in)
        if i > end_idx - fade_out:
            volume *= max(0.0, (end_idx - i) / max(1, fade_out))
        for mark_start, mark_end, _mark_vol in marks:
            if mark_start <= t <= mark_end:
                volume *= 0.48
                break
        samples[i] += music[(source_idx + local) % len(music)] * volume


def build_bed(samples: list[float]) -> None:
    return


def add_terminal_clicks(samples: list[float], rng: random.Random) -> None:
    ns = runpy.run_path(str(RENDER_SCRIPT))
    events = ns["build_events"]()

    for ev in events:
        if ev.mode != "typed" or not ev.text or ev.text == "\f":
            continue
        duration = min(len(ev.text) / max(ev.speed, 1.0), 5.0)
        t = ev.start + rng.uniform(0.02, 0.08)
        while t < ev.start + duration:
            add_click(samples, t, rng.uniform(0.0006, 0.0018), rng)
            t += rng.uniform(0.11, 0.24)


def build_modem_markers() -> list[tuple[float, float, float]]:
    ns = runpy.run_path(str(RENDER_SCRIPT))
    events = ns["build_events"]()

    markers = [(0.10, 3.4, 0.08)]

    for ev in events:
        text = (ev.text or "").strip()
        if not text:
            continue

        if "ATDT" in text:
            duration = 5.4
            gain = 0.060
            if "5550118" in text or "5550190" in text:
                duration = 6.6
                gain = 0.068
            markers.append((ev.start + 0.06, duration, gain))
            continue

        if text.startswith("W0 555-0107  CARRIER"):
            markers.append((ev.start + 0.10, 2.4, 0.035))
            continue

        if text in {"CONNECT 300", "CONNECT 1200"}:
            markers.append((max(0.0, ev.start - 1.2), 2.0, 0.030))
            continue

        if text == "NO CARRIER":
            markers.append((ev.start + 0.05, 1.2, 0.026))

    return markers


def build_modem_markers_ranges(modem_marks: list[tuple[float, float, float]]) -> list[tuple[float, float, float]]:
    return [
        (start, start + duration, gain)
        for start, duration, gain in modem_marks
    ]


def build_attack_tones(samples: list[float], rng: random.Random) -> None:
    return


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=str(OUT_DEFAULT), help="Output WAV path.")
    parser.add_argument("--modem", default="", help="48kHz PCM WAV with real modem tones.")
    parser.add_argument("--intro-music", default="", help="48kHz PCM WAV used for the opening 10 seconds.")
    parser.add_argument("--bed-music", default="", help="48kHz PCM WAV used as the main instrumental bed.")
    parser.add_argument(
        "--music",
        action="append",
        default=[],
        help="Legacy music layer input. Prefer --intro-music and --bed-music.",
    )
    args = parser.parse_args()

    frame_count = int(DURATION * RATE)
    samples = [0.0] * frame_count
    rng = random.Random(1983)

    base_modem_bed(samples)
    build_bed(samples)
    add_terminal_clicks(samples, rng)
    build_attack_tones(samples, rng)

    modem_marks = build_modem_markers()
    music_marks = build_modem_markers_ranges(modem_marks)

    if args.intro_music:
        add_music_layer(
            samples,
            Path(args.intro_music),
            level=0.150,
            start_at=0.0,
            stop_at=10.4,
            fade_in_s=0.9,
            fade_out_s=1.6,
            modem_marks=music_marks,
        )

    if args.bed_music:
        add_music_layer(
            samples,
            Path(args.bed_music),
            level=0.120,
            start_at=9.6,
            source_offset=0.0,
            fade_in_s=6.0,
            fade_out_s=11.0,
            modem_marks=music_marks,
        )

    if not args.intro_music and not args.bed_music:
        for music in args.music:
            add_music_layer(
                samples,
                Path(music),
                level=0.115,
                start_at=4.8,
                source_offset=0.0,
                modem_marks=music_marks,
            )
    if args.modem:
        modem_data, rate = read_mono_wav(Path(args.modem))
        if rate != RATE:
            raise ValueError(f"Modem sample rate is {rate}, expected {RATE}")
        for marker_time, marker_dur, marker_gain in modem_marks:
            add_clip(samples, modem_data, marker_time, marker_gain, marker_dur)

    write_mono_wav(samples, Path(args.output), RATE)


if __name__ == "__main__":
    main()
