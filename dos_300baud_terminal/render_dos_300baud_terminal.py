#!/usr/bin/env python3
"""Render a fictional 1980s 300 baud terminal-only screen recording."""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 56
FRAME_COUNT = FPS * DURATION
INTRO_BLACK = 1.0
OUT_DIR = Path("/tmp/haxx0r_dos_300baud_frames")

BG = (0, 0, 0)
AMBER = (238, 167, 58)
AMBER_DIM = (122, 78, 29)
AMBER_HOT = (255, 202, 92)
CURSOR = (255, 215, 110)

FONT_PATHS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/liberation2/LiberationMono-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
)


def load_font(size: int) -> ImageFont.ImageFont:
    for path in FONT_PATHS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT = load_font(25)
FONT_SMALL = load_font(16)
FONT_STATUS = load_font(14)

COLS = 80
ROWS = 24
CHAR_W = 14
LINE_H = 26
LEFT = 76
TOP = 52


SCRIPT: list[tuple[float, str]] = [
    (0.10, "A>MODE COM1:300,N,8,1"),
    (1.65, "COM1: 300,N,8,1"),
    (2.70, "A>MEX"),
    (3.65, "MEX-80 V1.14"),
    (4.80, "MEX>SET PORT MODEM"),
    (5.95, "MEX>SET BAUD 300"),
    (7.25, "MEX>TERM"),
    (8.45, "TERMINAL MODE.  ^] TO RETURN TO MEX."),
    (10.10, "AT"),
    (10.80, "OK"),
    (11.45, "AT&F"),
    (12.30, "OK"),
    (12.95, "ATE1V1Q0"),
    (13.95, "OK"),
    (14.60, "ATX4&C1&D2"),
    (15.75, "OK"),
    (16.40, "ATM1L2"),
    (17.20, "OK"),
    (17.85, "ATS0=0"),
    (18.70, "OK"),
    (19.35, "ATDT5550113"),
    (21.75, "CONNECT 300"),
    (23.10, ""),
    (23.35, "SCHOOL DISTRICT DATA CENTER"),
    (24.65, "REMOTE PORT: 03  TERM: VT100  SPEED: 300"),
    (26.30, "LOGIN: MHACKER"),
    (27.85, "PASSWORD: ********"),
    (29.45, "WELCOME TO SCHOOLNET-80"),
    (30.80, "LAST LOGIN: 04-MAY-86 21:42"),
    (32.00, ""),
    (32.25, "SCHOOLNET> LIST"),
    (33.40, "1 STUDENT DIRECTORY"),
    (34.20, "2 GRADE POSTING"),
    (35.00, "3 ATTENDANCE"),
    (35.80, "4 LIBRARY"),
    (36.60, "5 QUIT"),
    (37.50, "SCHOOLNET> 2"),
    (38.70, "GRADE POSTING"),
    (39.45, "STUDENT ID: 0113"),
    (40.70, "NAME: MASTERHACKER"),
    (41.55, "ALGEBRA II       D+"),
    (42.30, "HISTORY          C-"),
    (43.05, "CHEMISTRY        B-"),
    (43.80, "COMPUTER LAB     A"),
    (44.80, ""),
    (45.05, "COMMAND: CHANGE ALGEBRA II A"),
    (47.00, "CONFIRM Y/N? Y"),
    (48.15, "WRITING RECORD..."),
    (50.05, "VERIFY OK"),
    (51.00, "SCHOOLNET> QUIT"),
    (52.10, "LOGOFF COMPLETE"),
    (53.25, "NO CARRIER"),
]


def rgba(color: tuple[int, int, int], alpha: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], alpha


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def visible_lines(t: float) -> tuple[list[str], str]:
    lines: list[str] = []
    current = ""
    for start, line in SCRIPT:
        if t < start:
            break
        # 300 baud is about 30 characters per second at 10 bits per char.
        chars = int((t - start) * 30)
        if chars < len(line):
            current = line[:chars]
            break
        lines.append(line)
    return lines[-ROWS:], current


def draw_terminal_text(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    lines, current = visible_lines(t)

    y = TOP
    for idx, line in enumerate(lines):
        color = AMBER_HOT if idx == len(lines) - 1 and line.endswith("UPDATED") else AMBER
        draw.text((LEFT, y), line[:COLS], font=FONT, fill=rgba(color, 235))
        y += LINE_H

    if current:
        draw.text((LEFT, y), current[:COLS], font=FONT, fill=rgba(AMBER_HOT, 245))
        cursor_x = LEFT + min(len(current), COLS) * CHAR_W
        cursor_y = y + 3
    else:
        cursor_x = LEFT
        cursor_y = min(TOP + len(lines) * LINE_H + 3, TOP + (ROWS - 1) * LINE_H + 3)

    if int(t * 2.0) % 2 == 0:
        draw.rectangle((cursor_x, cursor_y, cursor_x + 13, cursor_y + 19), fill=rgba(CURSOR, 220))


def draw_status(img: Image.Image, t: float) -> None:
    return


def add_capture_imperfections(img: Image.Image, t: float) -> Image.Image:
    # Keep it subtle: this should read like a terminal capture, not a graphics demo.
    if int(t * FPS) % 37 == 0:
        dx = 1 if int(t * 10) % 2 == 0 else -1
        shifted = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
        shifted.alpha_composite(img, (dx, 0))
        img = shifted

    return img


def fade_from_black(img: Image.Image, t: float) -> Image.Image:
    fade = clamp(t / 1.4, 0, 1)
    if fade >= 1:
        return img
    black = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
    return Image.blend(black, img, fade)


def render_frame(frame: int) -> Image.Image:
    absolute_t = frame / FPS
    img = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
    if absolute_t < INTRO_BLACK:
        return img.convert("RGB")

    t = absolute_t - INTRO_BLACK
    draw_terminal_text(img, t)
    draw_status(img, t)
    img = add_capture_imperfections(img, t)
    img = fade_from_black(img, t)
    return img.convert("RGB")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("frame_*.png"):
        old.unlink()

    for frame in range(FRAME_COUNT):
        render_frame(frame).save(OUT_DIR / f"frame_{frame:05d}.png", optimize=False)
        if frame % FPS == 0:
            print(f"rendered {frame // FPS:02d}s / {DURATION}s")
    print(f"frames: {OUT_DIR}")


if __name__ == "__main__":
    main()
