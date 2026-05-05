#!/usr/bin/env python3
"""Render a fictional old-school haxx0r CRT animation as PNG frames."""

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 36
FRAME_COUNT = FPS * DURATION
INTRO_BLACK = 1.5
OUT_DIR = Path("/tmp/haxx0r_school_frames")

BLACK = (0, 3, 4)
GREEN = (0, 255, 112)
DIM_GREEN = (12, 92, 44)
AMBER = (255, 176, 42)
DIM_AMBER = (128, 72, 24)
CYAN = (20, 220, 255)
MAGENTA = (255, 50, 180)
RED = (255, 64, 64)
WHITE = (210, 255, 224)

FONT_PATHS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
)


def load_font(size: int) -> ImageFont.ImageFont:
    for path in FONT_PATHS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT_MICRO = load_font(12)
FONT_TINY = load_font(14)
FONT_SMALL = load_font(18)
FONT_BODY = load_font(22)
FONT_MED = load_font(30)
FONT_BIG = load_font(48)
FONT_HUGE = load_font(72)


def rgba(color: tuple[int, int, int], alpha: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], alpha


def text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    value: str,
    font: ImageFont.ImageFont,
    color: tuple[int, int, int] = GREEN,
    alpha: int = 235,
) -> None:
    draw.text(xy, value, font=font, fill=rgba(color, alpha))


def box(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int, int, int],
    outline: tuple[int, int, int] = GREEN,
    fill: tuple[int, int, int, int] = (0, 12, 8, 185),
    width: int = 2,
) -> None:
    draw.rectangle(xy, fill=fill, outline=rgba(outline, 140), width=width)


def draw_scanlines(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    for y in range(0, HEIGHT, 3):
        draw.line((0, y, WIDTH, y), fill=(0, 0, 0, 82), width=1)
    for y in range(1, HEIGHT, 9):
        draw.line((0, y, WIDTH, y), fill=rgba(GREEN, 11), width=1)
    tracking = int((math.sin(t * 4.3) + 1) * HEIGHT / 2)
    draw.rectangle((0, tracking, WIDTH, tracking + 5), fill=rgba(WHITE, 18))
    draw.rectangle((18, 18, WIDTH - 18, HEIGHT - 18), outline=rgba(GREEN, 78), width=3)
    draw.rectangle((0, 0, WIDTH, HEIGHT), outline=rgba(DIM_GREEN, 120), width=14)


def draw_crt_glow(img: Image.Image, t: float) -> Image.Image:
    glow = img.filter(ImageFilter.GaussianBlur(radius=1.3))
    return Image.blend(img, glow, 0.18 + 0.04 * math.sin(t * 9))


BOOT_LINES = [
    "clear",
    "C:\\HAXXOR> phreak.exe /tone:2600 /vibe:oldschool",
    "modem: ATDT 555-0133",
    "carrier: 14400 baud",
    "ANSI BBS gateway online",
    "loading MASTERHACKER profile",
    "mounting SCHOOLNET-386 simulation",
]

GRADE_ROWS = [
    ("HISTORY", "C-", "A+"),
    ("ALGEBRA", "D+", "A"),
    ("CHEMISTRY", "B-", "A+"),
    ("ENGLISH", "C", "A"),
    ("COMPUTER LAB", "A", "A++"),
]

OTHER_SYSTEMS = [
    ("ARCADE HIGH SCORE", "PLAYER MASTERHACKER", "9999990"),
    ("LIBRARY TERMINAL", "LATE FEES", "$0.00"),
    ("CAFETERIA MENU", "PIZZA COUNT", "INFINITE"),
    ("CITY MAP NODE", "TRAFFIC LIGHTS", "DISCO MODE"),
    ("SATELLITE TV", "CHANNEL LOCK", "OPEN"),
]

RAIN = "01ABCDEF!@#$%^&*<>[]{}+=?/\\"
RAIN_COLUMNS: list[dict[str, object]] = []
rand = random.Random(1987)
for x in range(-30, WIDTH + 40, 22):
    RAIN_COLUMNS.append(
        {
            "x": x + rand.randint(-4, 4),
            "offset": rand.uniform(-HEIGHT, HEIGHT),
            "speed": rand.uniform(55, 180),
            "chars": "".join(rand.choice(RAIN) for _ in range(90)),
        }
    )


def draw_background(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    draw.rectangle((0, 0, WIDTH, HEIGHT), fill=(0, 8, 6, 255))
    for col in RAIN_COLUMNS:
        x = int(col["x"])
        head = (float(col["offset"]) + t * float(col["speed"])) % (HEIGHT + 200) - 100
        chars = str(col["chars"])
        for i in range(10):
            y = int(head - i * 20)
            if -20 < y < HEIGHT:
                color = AMBER if i < 2 and int(t * 2) % 3 == 0 else GREEN
                text(draw, (x, y), chars[(i + int(t * 10)) % len(chars)], FONT_SMALL, color, max(20, 110 - i * 9))
    for y in range(96, HEIGHT, 64):
        draw.line((0, y, WIDTH, y), fill=rgba(DIM_GREEN, 28), width=1)
    for x in range(0, WIDTH, 80):
        draw.line((x, 0, x, HEIGHT), fill=rgba(DIM_GREEN, 14), width=1)


def draw_header(draw: ImageDraw.ImageDraw, t: float, label: str) -> None:
    draw.rectangle((34, 32, WIDTH - 34, 78), fill=(0, 28, 18, 225), outline=rgba(AMBER, 150), width=2)
    text(draw, (54, 45), "PUTER // ELITE 113 SCHOOLNET SESSION", FONT_SMALL, AMBER, 235)
    text(draw, (548, 45), "MASTERHAXX0R", FONT_SMALL, CYAN, 235)
    text(draw, (774, 45), label, FONT_SMALL, GREEN, 220)
    blink = "ON" if int(t * 5) % 2 == 0 else "STBY"
    text(draw, (1100, 45), f"CRT:{blink}", FONT_SMALL, AMBER, 220)


def typed_lines(draw: ImageDraw.ImageDraw, origin: tuple[int, int], lines: list[str], t: float, speed: float = 18) -> None:
    chars_visible = max(0, int(t * speed))
    x, y = origin
    consumed = 0
    for line in lines:
        remaining = chars_visible - consumed
        if remaining <= 0:
            break
        show = line[:remaining]
        text(draw, (x, y), show, FONT_BODY, GREEN, 230)
        if remaining < len(line):
            text(draw, (x + int(len(show) * 13.2), y), "_", FONT_BODY, AMBER, 240)
            break
        consumed += len(line) + 8
        y += 34


def scene_boot(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    draw_header(draw, t, "BOOTSTRAP")
    box(draw, (70, 112, 790, 622), AMBER, (0, 12, 7, 210))
    text(draw, (96, 140), "BBS NODE 0x113 // NIGHT SHIFT", FONT_MED, AMBER, 235)
    typed_lines(draw, (100, 206), BOOT_LINES, t, 20)
    if t > 3.8:
        pulse = int(150 + 90 * math.sin(t * 8))
        text(draw, (130, 555), "PRESS ANY KEY TO ENTER SCHOOLNET-386", FONT_MED, CYAN, pulse)

    box(draw, (850, 145, 1186, 576), GREEN, (0, 16, 12, 188))
    ascii_phone = [
        "     .--------.",
        "    /  .----.  \\",
        "   |  / 2600 \\  |",
        "   | |  BEEP | |",
        "   |  \\______/  |",
        "    \\   ====   /",
        "     '--------'",
        "      MODEM RING",
    ]
    for i, line in enumerate(ascii_phone):
        color = CYAN if i == 2 else GREEN
        text(draw, (890, 190 + i * 31), line, FONT_BODY, color, 210)


def scene_gradebook(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    draw_header(draw, t, "SCHOOLNET-386")
    box(draw, (52, 104, 1228, 650), GREEN, (0, 10, 9, 218))
    text(draw, (80, 126), "FICTIONAL GRADEBOOK TERMINAL", FONT_MED, AMBER, 238)
    text(draw, (80, 168), "STUDENT: MASTERHACKER     HOMEROOM: 0x113     TERM: SPRING 1987", FONT_BODY, GREEN, 230)
    draw.line((80, 213, 1200, 213), fill=rgba(AMBER, 150), width=2)
    headers = ["COURSE", "OLD", "NEW", "STATUS"]
    xs = [110, 520, 690, 850]
    for x, h in zip(xs, headers):
        text(draw, (x, 232), h, FONT_BODY, CYAN, 230)

    progress = max(0, min(len(GRADE_ROWS), int(t * 0.72)))
    edit_phase = (t * 0.72) % 1
    for i, (course, old, new) in enumerate(GRADE_ROWS):
        y = 282 + i * 62
        draw.rectangle((92, y - 10, 1178, y + 42), fill=(0, 25, 15, 105 if i % 2 else 70))
        text(draw, (110, y), course, FONT_BODY, GREEN, 225)
        text(draw, (520, y), old, FONT_BODY, RED if i >= progress else DIM_AMBER, 220)
        if i < progress:
            text(draw, (690, y), new, FONT_BODY, AMBER, 245)
            text(draw, (850, y), "PATCHED", FONT_BODY, CYAN, 230)
        elif i == progress and progress < len(GRADE_ROWS):
            cursor = "_" if int(t * 6) % 2 else " "
            current = new[: max(1, int(edit_phase * (len(new) + 1)))]
            text(draw, (690, y), current + cursor, FONT_BODY, AMBER, 245)
            text(draw, (850, y), "EDITING", FONT_BODY, MAGENTA, 220)
        else:
            text(draw, (690, y), "--", FONT_BODY, DIM_GREEN, 160)
            text(draw, (850, y), "QUEUED", FONT_BODY, DIM_GREEN, 170)

    bar_w = int(860 * min(1.0, t / 8.4))
    draw.rectangle((210, 585, 1070, 610), outline=rgba(AMBER, 170), width=2)
    draw.rectangle((212, 587, 212 + bar_w, 608), fill=rgba(AMBER, 190))
    text(draw, (540, 616), "TRANSCRIPT REALITY DISTORTION FIELD", FONT_SMALL, GREEN, 215)


def scene_admin(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    draw_header(draw, t, "ADMIN AFTERIMAGE")
    box(draw, (58, 105, 610, 642), AMBER, (0, 10, 8, 215))
    text(draw, (84, 128), "PRINCIPAL OFFICE TERMINAL", FONT_MED, AMBER, 238)
    script = [
        "C:\\ADMIN> open locker-map",
        "locker combination noise: muted",
        "detention database: temporarily confused",
        "hall pass printer: infinite mode",
        "bell schedule: synthwave remix queued",
        "yearbook quote: PUTER WAS HERE",
    ]
    typed_lines(draw, (88, 190), script, t, 17)

    box(draw, (660, 105, 1222, 642), GREEN, (0, 11, 10, 208))
    text(draw, (690, 130), "ASCII SCHOOL MAP", FONT_MED, CYAN, 230)
    school = [
        "       __________________________",
        "      /\\                         \\",
        "     /  \\   OLD SCHOOL HIGH       \\",
        "    /____\\_________________________\\",
        "    | []  []   []   []   []   []  |",
        "    |  CAFETERIA   LAB   OFFICE   |",
        "    |_____________________________|",
        "       |__|  MASTERHACKER  |__|",
    ]
    for i, line in enumerate(school):
        text(draw, (700, 212 + i * 34), line, FONT_BODY, GREEN if i != 2 else AMBER, 225)
    for i in range(9):
        x = 725 + i * 48
        y = 560 + int(math.sin(t * 5 + i) * 8)
        draw.rectangle((x, y, x + 24, y + 24), fill=rgba(CYAN if i % 2 else MAGENTA, 120))


def scene_other_systems(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    draw_header(draw, t, "CHAINED SIDE QUESTS")
    for idx, (title, field, value) in enumerate(OTHER_SYSTEMS):
        col = idx % 2
        row = idx // 2
        x0 = 65 + col * 590
        y0 = 112 + row * 172
        x1 = x0 + 535
        y1 = y0 + 134
        active = int(t * 1.35) >= idx
        color = CYAN if idx % 2 else AMBER
        box(draw, (x0, y0, x1, y1), color if active else DIM_GREEN, (0, 12, 9, 198))
        text(draw, (x0 + 18, y0 + 18), title, FONT_BODY, color if active else DIM_GREEN, 230)
        text(draw, (x0 + 18, y0 + 58), field, FONT_SMALL, GREEN, 210)
        if active:
            jitter = "█" if int(t * 10 + idx) % 3 == 0 else ""
            text(draw, (x0 + 260, y0 + 54), value + jitter, FONT_MED, AMBER, 238)
            text(draw, (x0 + 18, y0 + 100), "RESULT: OWNED BY THE VIBE", FONT_SMALL, CYAN, 220)
        else:
            text(draw, (x0 + 260, y0 + 54), "WAITING", FONT_MED, DIM_GREEN, 180)

    cx, cy = WIDTH // 2, 620
    for i in range(14):
        angle = t * 1.8 + i * math.tau / 14
        r = 46 + 18 * math.sin(t * 3 + i)
        x = cx + int(math.cos(angle) * r * 4.6)
        y = cy + int(math.sin(angle) * r)
        draw.line((cx, cy, x, y), fill=rgba(GREEN, 60), width=1)
        draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=rgba(MAGENTA if i % 3 == 0 else CYAN, 170))
    text(draw, (455, 654), "GLOBAL NONSENSE BUS: CONNECTED", FONT_SMALL, AMBER, 225)


def scene_final(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    draw_header(draw, t, "FINAL REPORT")
    draw.rectangle((0, 0, WIDTH, HEIGHT), fill=(0, 18, 10, 70))
    msg = "REPORT CARD: A+"
    sub = "MASTERHACKER CHANGED THE VIBE, NOT THE LAW"
    if int(t * 7) % 2 == 0 or t > 4.5:
        bbox = draw.textbbox((0, 0), msg, font=FONT_HUGE)
        x = (WIDTH - (bbox[2] - bbox[0])) // 2
        text(draw, (x + 5, 247), msg, FONT_HUGE, MAGENTA, 170)
        text(draw, (x, 242), msg, FONT_HUGE, AMBER, 245)
        sb = draw.textbbox((0, 0), sub, font=FONT_MED)
        sx = (WIDTH - (sb[2] - sb[0])) // 2
        text(draw, (sx, 338), sub, FONT_MED, GREEN, 230)

    ascii_stack = [
        "       ___________________________",
        "      |  SCHOOLNET  |  ARCADE    |",
        "      |-------------+------------|",
        "      |  LIBRARY    |  CAFETERIA |",
        "      |-------------+------------|",
        "      |  TV SIGNAL  |  CITY MAP  |",
        "      |__________________________|",
    ]
    for i, line in enumerate(ascii_stack):
        text(draw, (412, 440 + i * 25), line, FONT_SMALL, CYAN if i % 2 else GREEN, 220)


def apply_glitches(img: Image.Image, frame: int, t: float) -> Image.Image:
    rng = random.Random(frame * 17 + 113)
    hot = any(start <= t <= end for start, end in [(5.8, 6.5), (12.4, 13.4), (20.8, 22.0), (29.4, 31.2)])
    if not hot and rng.random() > 0.06:
        return img

    out = img.copy()
    draw = ImageDraw.Draw(out, "RGBA")
    for _ in range(6 if not hot else 20):
        y = rng.randint(35, HEIGHT - 35)
        h = rng.randint(2, 18)
        dx = rng.randint(-64, 64)
        crop = out.crop((0, y, WIDTH, min(HEIGHT, y + h)))
        out.paste(crop, (dx, y))
        if rng.random() < 0.45:
            draw.rectangle((0, y, WIDTH, y + 2), fill=rgba(MAGENTA if rng.random() < 0.5 else CYAN, 120))
    if hot:
        words = ["GRADE BUFFER OVERFLOW", "HALL PASS INTERRUPT", "A+ SIGNAL LOCK", "BBS TRACE JAM"]
        for _ in range(4):
            text(draw, (rng.randint(60, 760), rng.randint(90, 590)), rng.choice(words), FONT_BODY, MAGENTA, 150)
    return out


def render_scene(img: Image.Image, t: float) -> None:
    if t < 5.5:
        scene_boot(img, t)
    elif t < 14.5:
        scene_gradebook(img, t - 5.5)
    elif t < 22.5:
        scene_admin(img, t - 14.5)
    elif t < 31.0:
        scene_other_systems(img, t - 22.5)
    else:
        scene_final(img, t - 31.0)


def render_frame(frame: int) -> Image.Image:
    t = frame / FPS
    img = Image.new("RGBA", (WIDTH, HEIGHT), (*BLACK, 255))
    if t < INTRO_BLACK:
        return img.convert("RGB")

    scene_t = t - INTRO_BLACK
    draw_background(img, scene_t)
    render_scene(img, scene_t)
    draw_scanlines(img, t)
    img = apply_glitches(img, frame, scene_t)
    img = draw_crt_glow(img, t)
    return img.convert("RGB")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for frame in range(FRAME_COUNT):
        render_frame(frame).save(OUT_DIR / f"frame_{frame:05d}.png", optimize=False)
        if frame % FPS == 0:
            print(f"rendered {frame // FPS:02d}s / {DURATION}s")
    print(f"frames: {OUT_DIR}")


if __name__ == "__main__":
    main()
