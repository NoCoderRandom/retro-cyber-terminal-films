#!/usr/bin/env python3
"""Render a short fake terminal-intrusion animation as PNG frames."""

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 22
FRAME_COUNT = FPS * DURATION
OUT_DIR = Path("/tmp/haxx0r_gibson_frames")
INTRO_BLACK = 1.25

FONT_PATHS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
)

GREEN = (0, 255, 126)
SOFT_GREEN = (60, 210, 126)
DIM_GREEN = (12, 95, 58)
CYAN = (40, 220, 255)
MAGENTA = (255, 45, 210)
AMBER = (255, 190, 50)
BLACK = (1, 5, 7)


def font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in FONT_PATHS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT_TINY = font(14)
FONT_SMALL = font(18)
FONT_MED = font(24)
FONT_BIG = font(42)
FONT_HUGE = font(64)


RAIN_CHARS = "01ABCDEF#$%&*+-/<>=?@[]{}"
LOGS = [
    "dialing arcade payphone relay",
    "carrier detected: 2600hz clean",
    "packet storm armed",
    "probing gibson perimeter",
    "kernel lattice mapped",
    "trace killer loaded",
    "garbage file checksum spoofed",
    "root vector staged at 0x113",
    "dumping executive memory",
    "bypassing acid burn firewall",
    "zero cool cipher bridge open",
    "worm signature disarmed",
    "plague daemon boxed",
    "mainframe clock skewed",
    "trash node rerouted",
    "gibson vault key accepted",
    "masterhaxx0r session elevated",
    "puter says: access granted",
]

GIBSON_ASCII = [
    "        ________________________________",
    "       /  G I B S O N   MAINFRAME    /|",
    "      /_______________________________/ |",
    "      | [0x113] [ROOT] [TRACE: 00]   | |",
    "      | [###########] [VAULT OPEN]   | |",
    "      | [PHREAK] [CIPHER] [BURN]     | /",
    "      |______________________________|/",
]


def alpha(color: tuple[int, int, int], a: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], a


def draw_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    value: str,
    fnt: ImageFont.ImageFont,
    fill: tuple[int, int, int] | tuple[int, int, int, int] = GREEN,
) -> None:
    draw.text(xy, value, font=fnt, fill=fill)


def make_rain_columns() -> list[dict[str, object]]:
    rng = random.Random(113)
    columns: list[dict[str, object]] = []
    for x in range(-20, WIDTH + 40, 18):
        columns.append(
            {
                "x": x + rng.randint(-3, 3),
                "speed": rng.uniform(85, 240),
                "offset": rng.uniform(-HEIGHT, HEIGHT),
                "length": rng.randint(9, 28),
                "chars": "".join(rng.choice(RAIN_CHARS) for _ in range(80)),
            }
        )
    return columns


RAIN_COLUMNS = make_rain_columns()


def draw_matrix_rain(base: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    for col in RAIN_COLUMNS:
        x = int(col["x"])
        speed = float(col["speed"])
        offset = float(col["offset"])
        length = int(col["length"])
        chars = str(col["chars"])
        head = (offset + t * speed) % (HEIGHT + 260) - 130
        for i in range(length):
            y = int(head - i * 18)
            if -30 <= y <= HEIGHT:
                fade = max(28, 210 - i * 11)
                color = GREEN if i < 2 else SOFT_GREEN
                draw_text(draw, (x, y), chars[(i + int(t * 12)) % len(chars)], FONT_SMALL, alpha(color, fade))


def draw_grid(base: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    horizon = 430
    for y in range(horizon, HEIGHT + 80, 32):
        p = (y - horizon) / (HEIGHT - horizon)
        draw.line([(0, y), (WIDTH, y)], fill=alpha(DIM_GREEN, int(70 * p)), width=1)
    vanishing = (WIDTH // 2, horizon)
    for x in range(-WIDTH, WIDTH * 2, 90):
        wobble = int(math.sin(t * 1.9 + x * 0.01) * 7)
        draw.line([(vanishing[0], vanishing[1]), (x + wobble, HEIGHT)], fill=alpha(DIM_GREEN, 55), width=1)


def draw_header(base: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    draw.rectangle((0, 0, WIDTH, 54), fill=(2, 18, 16, 225), outline=alpha(GREEN, 110))
    pulse = int(150 + 80 * math.sin(t * 8))
    draw_text(draw, (24, 16), "PUTER // GIBSON INTRUSION CONSOLE", FONT_SMALL, alpha(GREEN, 235))
    draw_text(draw, (524, 16), "MASTERHAXX0R", FONT_SMALL, alpha(CYAN, 230))
    draw_text(draw, (730, 16), "ELITE 113", FONT_SMALL, alpha(AMBER, pulse))
    draw_text(draw, (980, 16), f"T+{t:05.2f}  TRACE: {max(0, int(99 - t * 4)):02d}%", FONT_SMALL, alpha(GREEN, 220))


def draw_terminal(base: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    x0, y0, x1, y1 = 42, 82, 590, 640
    draw.rectangle((x0, y0, x1, y1), fill=(0, 12, 10, 218), outline=alpha(GREEN, 145), width=2)
    draw.rectangle((x0, y0, x1, y0 + 34), fill=(0, 40, 30, 210))
    draw_text(draw, (x0 + 14, y0 + 8), "root@puter:/usr/gibson$ breach --style=movie", FONT_TINY, alpha(GREEN, 245))

    reveal = min(len(LOGS), int(t * 1.15) + 1)
    start = max(0, reveal - 18)
    y = y0 + 54
    for idx in range(start, reveal):
        marker = ">" if idx % 3 else "#"
        line = f"{marker} {LOGS[idx]}"
        color = GREEN if idx % 4 else CYAN
        draw_text(draw, (x0 + 18, y), line[:55], FONT_SMALL, alpha(color, 215))
        y += 27

    cursor_on = int(t * 4) % 2 == 0
    cursor = "_" if cursor_on else " "
    draw_text(draw, (x0 + 18, y1 - 38), f"> inject --payload=beat_drop {cursor}", FONT_SMALL, alpha(AMBER, 235))


def draw_gibson(base: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    x0, y0, x1, y1 = 640, 95, 1236, 470
    draw.rectangle((x0, y0, x1, y1), fill=(0, 10, 14, 205), outline=alpha(CYAN, 140), width=2)
    draw_text(draw, (x0 + 22, y0 + 18), "THE GIBSON // VIRTUAL MAINFRAME", FONT_MED, alpha(CYAN, 230))

    spin = math.sin(t * 1.7)
    for line_no, line in enumerate(GIBSON_ASCII):
        tint = int(190 + 40 * math.sin(t * 3 + line_no))
        draw_text(draw, (x0 + 44 + int(spin * 6), y0 + 76 + line_no * 27), line, FONT_SMALL, alpha(GREEN, tint))

    cx, cy = x0 + 300, y0 + 265
    radius = 86
    pts: list[tuple[int, int]] = []
    for i in range(8):
        ang = t * 1.2 + i * math.tau / 8
        pts.append((int(cx + math.cos(ang) * radius), int(cy + math.sin(ang) * radius * 0.48)))
    for i, p in enumerate(pts):
        q = pts[(i + 1) % len(pts)]
        draw.line([p, q], fill=alpha(CYAN, 145), width=2)
        draw.line([p, (cx, cy)], fill=alpha(GREEN, 85), width=1)
    draw.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=alpha(MAGENTA, 210))
    draw_text(draw, (x0 + 36, y1 - 48), "STATUS: BREACH VISUALIZER // MPG123 SYNC LOCKED", FONT_SMALL, alpha(AMBER, 230))


def draw_status(base: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    x0, y0, x1, y1 = 640, 500, 1236, 640
    draw.rectangle((x0, y0, x1, y1), fill=(0, 12, 10, 215), outline=alpha(GREEN, 130), width=2)
    draw_text(draw, (x0 + 22, y0 + 18), "DATA EXFIL SCOPE", FONT_SMALL, alpha(GREEN, 230))
    rng = random.Random(4000 + int(t * FPS))
    for i in range(22):
        h = rng.randint(14, 88)
        bx = x0 + 24 + i * 25
        color = GREEN if i % 5 else MAGENTA
        draw.rectangle((bx, y1 - 22 - h, bx + 12, y1 - 22), fill=alpha(color, 115 + rng.randint(0, 90)))
    pct = min(100, int((t / DURATION) * 120))
    draw.rectangle((x0 + 22, y0 + 50, x1 - 22, y0 + 68), outline=alpha(CYAN, 160))
    draw.rectangle((x0 + 24, y0 + 52, x0 + 24 + int((x1 - x0 - 48) * pct / 100), y0 + 66), fill=alpha(CYAN, 180))
    draw_text(draw, (x1 - 150, y0 + 76), f"{pct:03d}%", FONT_BIG, alpha(CYAN, 230))


def draw_final_overlay(base: Image.Image, t: float) -> None:
    if t < 16.4:
        return
    draw = ImageDraw.Draw(base, "RGBA")
    strength = min(1.0, (t - 16.4) / 2.4)
    draw.rectangle((0, 0, WIDTH, HEIGHT), fill=(0, 20, 10, int(80 * strength)))
    if int(t * 6) % 2 == 0 or t > 19:
        msg = "ACCESS GRANTED"
        sub = "GIBSON VAULT OPEN // MASTERHAXX0R ONLINE"
        bbox = draw.textbbox((0, 0), msg, font=FONT_HUGE)
        tx = (WIDTH - (bbox[2] - bbox[0])) // 2
        draw_text(draw, (tx + 4, 286), msg, FONT_HUGE, alpha(MAGENTA, 175))
        draw_text(draw, (tx, 282), msg, FONT_HUGE, alpha(GREEN, 245))
        sb = draw.textbbox((0, 0), sub, font=FONT_MED)
        sx = (WIDTH - (sb[2] - sb[0])) // 2
        draw_text(draw, (sx, 358), sub, FONT_MED, alpha(CYAN, 230))


def apply_scanlines(base: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(base, "RGBA")
    for y in range(0, HEIGHT, 4):
        draw.line([(0, y), (WIDTH, y)], fill=(0, 0, 0, 68), width=1)
    v = int(22 + 14 * math.sin(t * 7))
    draw.rectangle((0, 0, WIDTH, HEIGHT), outline=alpha(GREEN, v), width=8)


def apply_glitch(base: Image.Image, frame: int, t: float) -> Image.Image:
    rng = random.Random(9000 + frame)
    hot = (2.5 < t < 3.2) or (8.7 < t < 9.4) or (15.0 < t < 16.0) or (18.4 < t < 20.2)
    if not hot and rng.random() > 0.07:
        return base

    img = base.copy()
    draw = ImageDraw.Draw(img, "RGBA")
    stripes = 4 if not hot else 14
    for _ in range(stripes):
        y = rng.randint(45, HEIGHT - 30)
        h = rng.randint(3, 22)
        dx = rng.randint(-42, 42)
        crop = img.crop((0, y, WIDTH, min(HEIGHT, y + h)))
        img.paste(crop, (dx, y))
        if hot and rng.random() < 0.55:
            color = MAGENTA if rng.random() < 0.5 else CYAN
            draw.rectangle((0, y, WIDTH, y + 2), fill=alpha(color, 150))
    if hot:
        for _ in range(5):
            y = rng.randint(70, HEIGHT - 80)
            draw_text(draw, (rng.randint(80, WIDTH - 520), y), "0x113 GIBSON TRACE SPOOF", FONT_MED, alpha(MAGENTA, 130))
    return img


def render_frame(frame: int) -> Image.Image:
    t = frame / FPS
    base = Image.new("RGB", (WIDTH, HEIGHT), BLACK).convert("RGBA")
    if t < INTRO_BLACK:
        return base.convert("RGB")

    scene_t = t - INTRO_BLACK
    draw_grid(base, scene_t)
    draw_matrix_rain(base, scene_t)
    draw_header(base, scene_t)
    draw_terminal(base, scene_t)
    draw_gibson(base, scene_t)
    draw_status(base, scene_t)
    draw_final_overlay(base, scene_t)
    apply_scanlines(base, t)
    base = apply_glitch(base, frame, scene_t)
    return base.convert("RGB")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for frame in range(FRAME_COUNT):
        img = render_frame(frame)
        img.save(OUT_DIR / f"frame_{frame:05d}.png", optimize=False)
        if frame % FPS == 0:
            print(f"rendered {frame // FPS:02d}s / {DURATION}s")
    print(f"frames: {OUT_DIR}")


if __name__ == "__main__":
    main()
