#!/usr/bin/env python3
"""Render a cleaner fictional 1980s dial-in hacker movie animation."""

from __future__ import annotations

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 40
FRAME_COUNT = FPS * DURATION
INTRO_BLACK = 1.5
OUT_DIR = Path("/tmp/haxx0r_school_dialin_frames")

BLACK = (2, 3, 4)
WALL_TOP = (18, 20, 26)
WALL_BOTTOM = (10, 13, 18)
DESK = (72, 47, 32)
DESK_DARK = (38, 25, 19)
CRT_BODY = (145, 132, 112)
CRT_DARK = (77, 70, 63)
SCREEN_BLACK = (2, 9, 8)
AMBER = (255, 177, 58)
AMBER_DIM = (149, 88, 31)
AMBER_SOFT = (255, 210, 115)
GREEN_LED = (62, 255, 98)
RED_LED = (255, 65, 54)
CYAN = (64, 205, 230)
PAPER = (204, 188, 146)
INK = (35, 30, 25)

FONT_PATHS = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
)


def load_font(size: int) -> ImageFont.ImageFont:
    for path in FONT_PATHS:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


FONT_10 = load_font(10)
FONT_12 = load_font(12)
FONT_14 = load_font(14)
FONT_16 = load_font(16)
FONT_18 = load_font(18)
FONT_20 = load_font(20)
FONT_24 = load_font(24)
FONT_30 = load_font(30)
FONT_44 = load_font(44)
FONT_58 = load_font(58)


def rgba(color: tuple[int, int, int], alpha: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], alpha


def draw_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    value: str,
    font: ImageFont.ImageFont,
    color: tuple[int, int, int] = AMBER,
    alpha: int = 235,
) -> None:
    draw.text(xy, value, font=font, fill=rgba(color, alpha))


def lerp(a: int, b: int, t: float) -> int:
    return int(a + (b - a) * t)


def mix(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    return (lerp(c1[0], c2[0], t), lerp(c1[1], c2[1], t), lerp(c1[2], c2[2], t))


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def draw_room(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    for y in range(HEIGHT):
        p = y / max(1, HEIGHT - 1)
        draw.line((0, y, WIDTH, y), fill=mix(WALL_TOP, WALL_BOTTOM, p))

    moon = int(18 + 8 * math.sin(t * 0.7))
    draw.rectangle((56, 70, 230, 258), fill=(7, 12, 22, 235), outline=rgba((58, 69, 82), 210), width=4)
    for x in (102, 158):
        draw.line((x, 70, x, 258), fill=rgba((58, 69, 82), 150), width=2)
    draw.line((56, 164, 230, 164), fill=rgba((58, 69, 82), 150), width=2)
    draw.ellipse((180, 95, 214, 129), fill=rgba((210, 224, 196), moon))

    draw.rounded_rectangle((1016, 84, 1188, 238), radius=6, fill=rgba((24, 26, 31), 210), outline=rgba((92, 84, 72), 170), width=2)
    draw_text(draw, (1042, 112), "2600", FONT_44, CYAN, 170)
    draw_text(draw, (1042, 166), "NOTES", FONT_18, AMBER, 190)
    draw_text(draw, (1042, 194), "300 BAUD", FONT_14, AMBER_DIM, 220)

    draw.polygon([(0, 506), (1280, 488), (1280, 720), (0, 720)], fill=rgba(DESK_DARK, 255))
    draw.polygon([(0, 475), (1280, 456), (1280, 554), (0, 584)], fill=rgba(DESK, 255))
    for x in range(0, WIDTH, 96):
        draw.line((x, 474, x + 70, 572), fill=rgba((95, 61, 41), 45), width=2)


def draw_paper_notes(draw: ImageDraw.ImageDraw, t: float) -> None:
    draw.rounded_rectangle((74, 402, 268, 548), radius=3, fill=rgba(PAPER, 225), outline=rgba((105, 86, 55), 210), width=2)
    draw_text(draw, (94, 422), "DIAL-IN NOTES", FONT_14, INK, 210)
    notes = ["school node", "555-0113", "300 baud", "VT100", "after 10pm"]
    for i, line in enumerate(notes):
        draw_text(draw, (96, 454 + i * 17), line, FONT_12, INK, 200)
    draw.line((90, 446, 252, 446), fill=rgba((115, 88, 48), 110), width=1)
    if int(t * 2) % 2 == 0:
        draw.ellipse((236, 520, 246, 530), fill=rgba(RED_LED, 180))


def draw_cable(draw: ImageDraw.ImageDraw, points: list[tuple[int, int]], color=(23, 22, 20), width=5) -> None:
    if len(points) < 2:
        return
    draw.line(points, fill=rgba(color, 230), width=width, joint="curve")
    draw.line(points, fill=rgba((100, 94, 78), 40), width=max(1, width - 3), joint="curve")


def terminal_lines_for_time(t: float) -> list[str]:
    lines: list[str] = []

    if t < 8.2:
        script = [
            (0.2, "ATZ"),
            (1.0, "OK"),
            (1.7, "ATDT 555-0113"),
            (2.9, "DIALING SCHOOL DISTRICT NODE..."),
            (4.8, "RING"),
            (5.8, "CARRIER DETECTED"),
            (6.7, "CONNECT 300"),
            (7.5, "VT100 EMULATION READY"),
        ]
        for start, line in script:
            if t >= start:
                chars = int((t - start) * 24)
                lines.append(line[:chars])
        return lines[-11:]

    if t < 15.2:
        local = t - 8.2
        script = [
            (0.0, "SCHOOLNET-80  //  EVENING MAINTENANCE"),
            (1.0, "NODE: GUIDANCE-OFFICE-386"),
            (2.0, "USER: MASTERHACKER"),
            (3.0, "PASSWORD: ********"),
            (4.1, "ACCESS LEVEL: DRAMATIZED MOVIE MODE"),
            (5.4, "MENU: [1] GRADES  [2] BELL  [3] LIBRARY"),
            (6.4, "SELECT> 1"),
        ]
        for start, line in script:
            if local >= start:
                chars = int((local - start) * 25)
                lines.append(line[:chars])
        return lines[-11:]

    if t < 28.5:
        lines.extend(
            [
                "GRADEBOOK 1987 - FICTIONAL DISPLAY",
                "STUDENT: MASTERHACKER     HOMEROOM: 0x113",
                "",
                "COURSE          OLD       NEW       STATUS",
                "--------------------------------------------",
            ]
        )
        local = t - 15.2
        rows = [
            ("ALGEBRA II", "D+", "A", 1.0),
            ("HISTORY", "C-", "A+", 3.1),
            ("CHEMISTRY", "B-", "A", 5.2),
            ("ENGLISH", "C", "A-", 7.4),
            ("COMPUTER LAB", "A", "A++", 9.6),
        ]
        for course, old, new, start in rows:
            if local < start:
                lines.append(f"{course:<15} {old:<8} --        QUEUED")
            elif local < start + 1.4:
                cursor = "_" if int(t * 5) % 2 == 0 else " "
                typed = new[: max(1, int((local - start) * 3))]
                lines.append(f"{course:<15} {old:<8} {typed + cursor:<8} EDIT")
            else:
                lines.append(f"{course:<15} {old:<8} {new:<8} SAVED")
        if local > 11.2:
            lines.append("")
            lines.append("TRANSCRIPT CHECKSUM: 0xA113")
        if local > 12.2:
            lines.append("REPORT: A+ VIBE LOCKED")
        return lines[-13:]

    if t < 36.0:
        local = t - 28.5
        pages = [
            [
                "OTHER SYSTEMS // CINEMATIC NONSENSE",
                "",
                "ARCADE HIGH SCORE",
                "PLAYER: MASTERHACKER",
                "SCORE : 9999990",
                "STATUS: CABINET CHEERS QUIETLY",
            ],
            [
                "OTHER SYSTEMS // CINEMATIC NONSENSE",
                "",
                "LIBRARY TERMINAL",
                "LATE FEES: $0.00",
                "BOOK DUE: NEUROMANCER",
                "STATUS: CARD STAMPED",
            ],
            [
                "OTHER SYSTEMS // CINEMATIC NONSENSE",
                "",
                "CAFETERIA MENU",
                "PIZZA COUNT: INFINITE",
                "JELLO COLOR: ELECTRIC BLUE",
                "STATUS: LUNCH UPGRADED",
            ],
            [
                "OTHER SYSTEMS // CINEMATIC NONSENSE",
                "",
                "BELL SCHEDULE",
                "NEXT PERIOD: SYNTHWAVE LAB",
                "HALL PASS: VALID",
                "STATUS: PRINCIPAL CONFUSED",
            ],
        ]
        return pages[int(local / 1.9) % len(pages)]

    local = t - 36.0
    closing = [
        (0.0, "SAVING SESSION LOG..."),
        (0.8, "CLOSING MODEM LINK"),
        (1.6, "NO CARRIER"),
        (2.6, "MASTERHACKER: LOGGED OFF"),
    ]
    for start, line in closing:
        if local >= start:
            chars = int((local - start) * 24)
            lines.append(line[:chars])
    return lines


def draw_terminal_screen(t: float) -> Image.Image:
    screen = Image.new("RGBA", (600, 315), (*SCREEN_BLACK, 255))
    draw = ImageDraw.Draw(screen, "RGBA")

    glow = int(34 + 18 * math.sin(t * 2.7))
    draw.rectangle((0, 0, 599, 314), fill=(4, 16, 12, 255))
    draw.rounded_rectangle((8, 8, 592, 306), radius=18, outline=rgba(AMBER_DIM, 150), width=2)
    draw.rectangle((16, 16, 584, 299), fill=(2, 11, 9, 235))

    lines = terminal_lines_for_time(t)
    y = 28
    for idx, line in enumerate(lines):
        color = AMBER_SOFT if idx == len(lines) - 1 and int(t * 4) % 2 == 0 else AMBER
        draw_text(draw, (30, y), line, FONT_16, color, 235)
        y += 21

    if t < 8.2:
        status = "300 BAUD DIAL-IN"
    elif t < 15.2:
        status = "SCHOOLNET LOGIN"
    elif t < 28.5:
        status = "GRADEBOOK DISPLAY"
    elif t < 36.0:
        status = "OTHER SYSTEMS"
    else:
        status = "LOGOFF"
    draw_text(draw, (30, 278), status, FONT_12, AMBER_DIM, 225)
    draw_text(draw, (454, 278), f"T+{t:05.1f}", FONT_12, AMBER_DIM, 210)

    # Subtle CRT scanlines only inside the screen, kept low contrast for readability.
    for yline in range(18, 300, 5):
        draw.line((16, yline, 584, yline), fill=rgba((0, 0, 0), 55), width=1)
    draw.rectangle((18, 18, 582, 298), outline=rgba(AMBER, glow), width=1)
    screen = screen.filter(ImageFilter.GaussianBlur(0.18))
    return screen


def draw_monitor(draw: ImageDraw.ImageDraw, img: Image.Image, t: float) -> None:
    # Rear shadow.
    draw.rounded_rectangle((255, 92, 1017, 572), radius=42, fill=rgba((0, 0, 0), 125))

    # CRT shell.
    draw.rounded_rectangle((270, 86, 1002, 548), radius=38, fill=rgba(CRT_BODY, 255), outline=rgba((216, 199, 167), 190), width=3)
    draw.rounded_rectangle((302, 126, 965, 505), radius=30, fill=rgba(CRT_DARK, 255), outline=rgba((41, 38, 34), 210), width=3)

    screen_img = draw_terminal_screen(t)
    # Screen glow behind the tube.
    pulse = int(34 + 20 * math.sin(t * 1.8))
    draw.rounded_rectangle((330, 147, 952, 485), radius=28, fill=rgba(AMBER, pulse))
    img.alpha_composite(screen_img, (340, 155))

    # Screen glass shine, not covering text heavily.
    draw.arc((352, 166, 690, 360), 204, 254, fill=rgba((255, 242, 190), 42), width=3)
    draw.rounded_rectangle((340, 155, 940, 470), radius=24, outline=rgba((20, 18, 15), 230), width=5)

    # Bezel controls.
    draw.rounded_rectangle((965, 172, 987, 468), radius=9, fill=rgba((92, 84, 72), 230))
    for i, label in enumerate(("PWR", "BRI", "CONT")):
        y = 214 + i * 68
        draw.ellipse((970, y, 984, y + 14), fill=rgba((40, 38, 34), 240), outline=rgba((190, 174, 146), 120))
        draw_text(draw, (956, y + 20), label, FONT_10, (45, 40, 35), 225)
    led_on = int(t * 3) % 2 == 0
    draw.ellipse((970, 442, 986, 458), fill=rgba(GREEN_LED if led_on else (35, 70, 37), 220))

    # Stand.
    draw.rounded_rectangle((520, 536, 750, 588), radius=16, fill=rgba(CRT_BODY, 255), outline=rgba((80, 73, 62), 210), width=2)
    draw.rounded_rectangle((445, 580, 830, 620), radius=20, fill=rgba((113, 101, 84), 255), outline=rgba((61, 53, 44), 200), width=2)


def draw_keyboard(draw: ImageDraw.ImageDraw, t: float) -> None:
    draw.rounded_rectangle((360, 600, 920, 681), radius=14, fill=rgba((116, 108, 93), 255), outline=rgba((57, 52, 45), 230), width=3)
    key_w, key_h = 31, 16
    rows = [0, 1, 2, 3]
    for row in rows:
        count = 15 if row < 3 else 10
        offset = 388 + row * 12
        y = 614 + row * 16
        for col in range(count):
            x = offset + col * 34
            shade = 140 + ((col + row) % 3) * 12
            draw.rounded_rectangle((x, y, x + key_w, y + key_h), radius=3, fill=rgba((shade, shade - 10, shade - 25), 255), outline=rgba((54, 50, 45), 170))
    draw.rounded_rectangle((520, 666, 744, 681), radius=4, fill=rgba((150, 140, 120), 250), outline=rgba((60, 55, 48), 160))

    # Simple hand silhouettes typing during the middle.
    if 5.0 < t < 31.0:
        wiggle = math.sin(t * 13) * 4
        draw.ellipse((430 + wiggle, 646, 530 + wiggle, 710), fill=rgba((112, 78, 54), 185))
        draw.ellipse((720 - wiggle, 646, 820 - wiggle, 710), fill=rgba((112, 78, 54), 185))
        for i in range(4):
            draw.line((463 + i * 17 + wiggle, 642, 485 + i * 19 + wiggle, 620 + i % 2 * 6), fill=rgba((125, 88, 62), 200), width=8)
            draw.line((756 + i * 16 - wiggle, 642, 775 + i * 19 - wiggle, 620 + i % 2 * 6), fill=rgba((125, 88, 62), 200), width=8)


def draw_modem(draw: ImageDraw.ImageDraw, t: float) -> None:
    draw.rounded_rectangle((118, 566, 328, 652), radius=12, fill=rgba((44, 45, 42), 255), outline=rgba((118, 116, 98), 210), width=2)
    draw.rounded_rectangle((138, 586, 308, 614), radius=4, fill=rgba((15, 18, 17), 255), outline=rgba((94, 92, 78), 190))
    draw_text(draw, (152, 592), "HAYES 300", FONT_14, AMBER_DIM, 220)
    labels = ["AA", "CD", "RD", "SD", "TR"]
    for i, label in enumerate(labels):
        x = 150 + i * 31
        on = (i == 1 and t > 6.0) or (i in (2, 3) and int(t * (5 + i)) % 2 == 0) or (i == 0 and 3.0 < t < 7.0)
        color = GREEN_LED if on else (32, 64, 36)
        draw.ellipse((x, 626, x + 12, 638), fill=rgba(color, 230), outline=rgba((8, 20, 10), 230))
        draw_text(draw, (x - 2, 640), label, FONT_10, AMBER_DIM, 210)
    draw_cable(draw, [(324, 603), (396, 588), (492, 588)], width=5)
    draw_cable(draw, [(132, 606), (76, 600), (42, 555)], width=4)


def draw_phone(draw: ImageDraw.ImageDraw, t: float) -> None:
    draw_cable(draw, [(1035, 557), (998, 588), (943, 593)], width=5)
    draw.rounded_rectangle((1010, 470, 1190, 622), radius=24, fill=rgba((33, 36, 38), 255), outline=rgba((114, 116, 112), 190), width=2)
    draw.rounded_rectangle((1028, 430, 1170, 478), radius=22, fill=rgba((48, 51, 54), 255), outline=rgba((128, 130, 124), 190), width=2)
    draw.rounded_rectangle((1042, 500, 1158, 594), radius=12, fill=rgba((22, 25, 27), 255), outline=rgba((91, 92, 86), 180))
    for row in range(3):
        for col in range(3):
            x = 1060 + col * 34
            y = 516 + row * 24
            active = t < 4.5 and int((t * 3) % 9) == row * 3 + col
            draw.ellipse((x, y, x + 18, y + 18), fill=rgba(AMBER if active else (72, 74, 70), 220), outline=rgba((122, 124, 116), 170))
    draw_text(draw, (1027, 607), "line to school district", FONT_12, AMBER_DIM, 220)


def draw_status_panel(draw: ImageDraw.ImageDraw, t: float) -> None:
    draw.rounded_rectangle((1018, 264, 1190, 390), radius=7, fill=rgba((12, 14, 15), 220), outline=rgba((88, 85, 72), 150), width=2)
    if t < 8.2:
        label = "DIALING"
        meter = clamp(t / 8.2, 0, 1)
    elif t < 28.5:
        label = "CONNECTED 300"
        meter = 1
    elif t < 36.0:
        label = "SIDE QUESTS"
        meter = 1
    else:
        label = "LOGOFF"
        meter = clamp(1 - (t - 36.0) / 4.0, 0, 1)
    draw_text(draw, (1035, 284), label, FONT_16, AMBER, 225)
    draw.rectangle((1036, 326, 1170, 342), outline=rgba(AMBER_DIM, 210), width=1)
    draw.rectangle((1038, 328, 1038 + int(130 * meter), 340), fill=rgba(AMBER, 180))
    draw_text(draw, (1036, 352), "NO GREEN OVERLAY", FONT_12, CYAN, 190)


def draw_modem_wave(draw: ImageDraw.ImageDraw, t: float) -> None:
    if not (2.5 < t < 8.5):
        return
    x0, y0 = 492, 588
    points = []
    for i in range(130):
        x = x0 + i * 4
        y = y0 + int(math.sin(i * 0.32 + t * 18) * (7 + 3 * math.sin(t * 2)))
        points.append((x, y))
    draw.line(points, fill=rgba(AMBER, 105), width=2)
    draw_text(draw, (555, 558), "audible 300 baud handshake", FONT_12, AMBER_DIM, 220)


def draw_light_and_grain(img: Image.Image, t: float) -> Image.Image:
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay, "RGBA")
    # Warm screen spill on the desk and keyboard.
    alpha = int(18 + 16 * math.sin(t * 1.3))
    od.ellipse((212, 250, 1070, 760), fill=rgba(AMBER, alpha))
    img = Image.alpha_composite(img, overlay)

    rng = random.Random(7000 + int(t * FPS))
    gd = ImageDraw.Draw(img, "RGBA")
    for _ in range(60):
        x = rng.randint(0, WIDTH - 1)
        y = rng.randint(0, HEIGHT - 1)
        a = rng.randint(4, 13)
        gd.point((x, y), fill=(255, 232, 170, a))
    return img


def fade_from_black(img: Image.Image, t: float) -> Image.Image:
    fade = clamp(t / 2.2, 0, 1)
    if fade >= 1:
        return img
    black = Image.new("RGBA", (WIDTH, HEIGHT), (*BLACK, 255))
    return Image.blend(black, img, fade)


def render_frame(frame: int) -> Image.Image:
    t = frame / FPS
    img = Image.new("RGBA", (WIDTH, HEIGHT), (*BLACK, 255))
    if t < INTRO_BLACK:
        return img.convert("RGB")

    scene_t = t - INTRO_BLACK
    draw_room(img, scene_t)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_paper_notes(draw, scene_t)
    draw_monitor(draw, img, scene_t)
    draw_keyboard(draw, scene_t)
    draw_modem(draw, scene_t)
    draw_phone(draw, scene_t)
    draw_status_panel(draw, scene_t)
    draw_modem_wave(draw, scene_t)
    img = draw_light_and_grain(img, scene_t)
    img = fade_from_black(img, scene_t)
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
