#!/usr/bin/env python3
"""Render a staged 45-second r/masterhacker parody terminal capture."""

from __future__ import annotations

import argparse
import math
import random
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 45.0
FRAME_COUNT = int(FPS * DURATION)
INTRO_BLACK = 0.65
OUT_DIR = Path("/tmp/masterhacker_45s_frames")

BG = (1, 4, 3)
GREEN = (58, 255, 125)
GREEN_DIM = (15, 92, 48)
AMBER = (255, 179, 61)
AMBER_HOT = (255, 215, 116)
CYAN = (67, 220, 238)
MAGENTA = (255, 68, 185)
RED = (255, 78, 70)
WHITE = (218, 255, 222)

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


FONT_MICRO = load_font(12)
FONT_TINY = load_font(15)
FONT_SMALL = load_font(18)
FONT_TERM = load_font(24)
FONT_TITLE = load_font(34)
FONT_BIG = load_font(62)

LEFT = 68
TOP = 78
COLS = 80
ROWS = 21
CHAR_W = 14
LINE_H = 27
DEFAULT_SPEED = 47.0
PAUSE_SCALE = 0.65

TODAY = datetime(2026, 5, 4, 23, 48, 12)


@dataclass(frozen=True)
class Event:
    start: float
    text: str = ""
    clear: bool = False
    speed: float = DEFAULT_SPEED


def rgba(color: tuple[int, int, int], alpha: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], alpha


def build_events() -> list[Event]:
    raw: list[tuple[str | None, float, float | None]] = [
        ("A>DATE", 0.18, 52),
        ("Current date is Mon 05-04-2026", 0.28, 52),
        ("A>TIME", 0.16, 52),
        ("Current time is 23:48:12.42", 0.32, 52),
        ("A>TYPE MASTERS.TXT", 0.22, 52),
        ("R/MASTERHACKER BBS     555-0189   2400 8N1", 0.16, 54),
        ("R/MASTERHACKER IRCNET  555-0190   GW: BBS", 0.16, 54),
        ("R/MASTERHACKER FTP     555-0191   FILE DROP", 0.36, 54),
        ("A>QMODEM", 0.18, 52),
        ("QMODEM 4.2  DOS TERMINAL  2400,N,8,1", 0.20, 56),
        ("ATZ", 0.15, 50),
        ("OK", 0.12, 50),
        ("AT&F E1 V1 X4 M1 L2", 0.15, 50),
        ("OK", 0.12, 50),
        ("ATDT5550189", 0.72, 42),
        ("RING", 0.22, 42),
        ("CONNECT 2400", 0.28, 42),
        ("", 0.10, None),
        ("[carrier locked - ansi bbs gateway]", 0.22, 58),
        (None, 0.14, None),
        ("R/MASTERHACKER BBS  v2.6  NODE 03", 0.18, 56),
        ("DATE: 2026-05-04  SYSOP: AUTO-MOD  USERS: 13", 0.16, 58),
        ("HANDLE: MASTERHACKER", 0.14, 56),
        ("PASSWORD: ************", 0.22, 56),
        ("ACCESS: USER  ->  TRUSTED ANSI JANITOR", 0.20, 58),
        ("MAIN> READ MOTD", 0.12, 56),
        ("MOTD: do not hack the fake hacker board again", 0.16, 58),
        ("MAIN> GOTO IRC-GATE", 0.16, 56),
        ("IRC-GATE: tunnel to irc.masterhacker.invalid:6667", 0.18, 58),
        (None, 0.12, None),
        ("*** Connecting to irc.masterhacker.invalid (BBS gateway)", 0.14, 62),
        ("*** Looking up your extremely elite hostname", 0.10, 62),
        ("*** Found: dialup-0555-0189.local", 0.10, 62),
        ("NICK MASTERHACKER", 0.08, 66),
        ("USER mh 0 * :r/masterhacker field operator", 0.08, 66),
        (":server 001 MASTERHACKER :Welcome to r/masterhacker IRC", 0.10, 68),
        ("JOIN #masterhacker", 0.08, 68),
        (":ChanServ MODE #masterhacker +nt", 0.08, 70),
        (":topic #masterhacker :post screenshots or it did not happen", 0.08, 70),
        ("#masterhacker users: @AutoMod BBSBot ascii_wizard xX_n00b_Xx", 0.08, 72),
        ("PRIVMSG ChanServ :OP #masterhacker MASTERHACKER", 0.10, 72),
        (":ChanServ NOTICE MASTERHACKER :founder token matched BBS-089", 0.08, 72),
        (":ChanServ MODE #masterhacker +o MASTERHACKER", 0.08, 72),
        ("MODE #masterhacker +m", 0.08, 72),
        (":MASTERHACKER MODE #masterhacker +b *!*@script.kid", 0.07, 74),
        ("KICK #masterhacker xX_n00b_Xx :buffering your own montage", 0.07, 74),
        ("KICK #masterhacker ascii_wizard :reboot and return cooler", 0.07, 74),
        ("KICK #masterhacker BBSBot :too many beep boops", 0.07, 74),
        (":AutoMod PRIVMSG #masterhacker :wait did the joke become admin?", 0.08, 72),
        ("TOPIC #masterhacker :HACKED BY TODAY'S DATE 2026-05-04", 0.10, 72),
        ("MODE #masterhacker +o AutoMod", 0.08, 72),
        ("PRIVMSG #masterhacker :operators restored. irony payload complete.", 0.18, 72),
        (None, 0.10, None),
        ("A>FTP ftp.masterhacker.invalid", 0.14, 58),
        ("Connected to ftp.masterhacker.invalid.", 0.10, 58),
        ("220 r/masterhacker FTP ready - staged archive only", 0.10, 60),
        ("Name: MASTERHACKER", 0.08, 62),
        ("331 Password required", 0.08, 62),
        ("Password: ************", 0.10, 62),
        ("230 Logged in. Current directory: /pub/masterhacker", 0.10, 62),
        ("ftp> put OWNED_BY_DATE.TXT", 0.10, 62),
        ("150 Opening BINARY mode data connection", 0.08, 62),
        ("226 Transfer complete: 00000420 bytes", 0.08, 62),
        ("ftp> quote SITE NOTE 'this was a parody capture'", 0.12, 62),
        ("200 NOTE stored for the sysop", 0.16, 62),
        ("ftp> bye", 0.12, 62),
        ("221 Goodbye.", 0.20, 62),
        (None, 0.10, None),
        ("SESSION SUMMARY", 0.10, 58),
        ("BBS: entered through the front door", 0.08, 58),
        ("IRC: became op, kicked everyone, then restored AutoMod", 0.08, 58),
        ("FTP: uploaded one theatrical text file", 0.08, 58),
        ("DATE STAMP: MON 2026-05-04", 0.14, 58),
        ("NO REAL SERVERS WERE CONTACTED. NO CARRIER.", 0.60, 54),
    ]

    events: list[Event] = []
    now = 0.0
    for line, pause, speed in raw:
        if line is None:
            events.append(Event(now, clear=True))
            now += pause
            continue
        line = str(line)
        events.append(Event(now, line, speed=float(speed or DEFAULT_SPEED)))
        scaled_pause = pause if pause >= 0.55 else pause * PAUSE_SCALE
        now += len(line) / float(speed or DEFAULT_SPEED) + scaled_pause
    return events


EVENTS = build_events()


def line_color(line: str, current: bool = False) -> tuple[int, int, int]:
    upper = line.upper()
    if "NO REAL" in upper or "NO CARRIER" in upper or "KICK " in upper:
        return RED if "KICK " in upper else AMBER_HOT
    if upper.startswith("A>") or upper.startswith("FTP>") or upper.startswith("MAIN>"):
        return AMBER_HOT if current else AMBER
    if upper.startswith("***") or upper.startswith(":CHANSERV") or "MODE #MASTERHACKER" in upper:
        return CYAN
    if "MASTERHACKER" in upper or "HACKED BY" in upper or "SESSION SUMMARY" in upper:
        return MAGENTA
    if upper.startswith("[") or "CONNECT" in upper or "TRANSFER COMPLETE" in upper:
        return WHITE
    return GREEN


def visible_screen(t: float) -> tuple[list[str], str]:
    lines: list[str] = []
    current = ""

    for event in EVENTS:
        if t < event.start:
            break
        if event.clear:
            lines.clear()
            current = ""
            continue

        chars = int((t - event.start) * event.speed)
        if chars < len(event.text):
            current = event.text[: max(0, chars)]
            break

        lines.append(event.text)
        current = ""

    return lines[-ROWS:], current


def draw_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    value: str,
    font: ImageFont.ImageFont,
    color: tuple[int, int, int],
    alpha: int = 235,
) -> None:
    draw.text(xy, value, font=font, fill=rgba(color, alpha))


def draw_header(draw: ImageDraw.ImageDraw, t: float) -> None:
    clock = TODAY + timedelta(seconds=t)
    draw.rectangle((0, 0, WIDTH, 58), fill=rgba((0, 18, 12), 235))
    draw.line((0, 58, WIDTH, 58), fill=rgba(AMBER, 130), width=2)
    draw_text(draw, (34, 18), "MS-DOS 5.00 // R/MASTERHACKER FIELD TERMINAL", FONT_SMALL, AMBER, 240)
    draw_text(draw, (585, 18), "STAGED CAPTURE", FONT_SMALL, CYAN, 225)
    draw_text(draw, (830, 18), clock.strftime("%a %Y-%m-%d  %H:%M:%S"), FONT_SMALL, GREEN, 235)
    led = "CD" if t > 5.6 else "AA"
    draw_text(draw, (1168, 18), f"{led}:ON", FONT_SMALL, AMBER_HOT, 225)


def draw_footer(draw: ImageDraw.ImageDraw, t: float) -> None:
    draw.rectangle((0, HEIGHT - 42, WIDTH, HEIGHT), fill=rgba((0, 15, 10), 230))
    draw.line((0, HEIGHT - 42, WIDTH, HEIGHT - 42), fill=rgba(GREEN_DIM, 160), width=1)

    phases = [
        ("MODEM", 0.0, 8.6),
        ("BBS", 8.6, 16.1),
        ("IRC TAKEOVER", 16.1, 33.7),
        ("FTP", 33.7, 41.0),
        ("LOG", 41.0, 45.0),
    ]
    x = 42
    for name, start, end in phases:
        active = start <= t < end
        color = AMBER_HOT if active else GREEN_DIM
        draw.rectangle((x, HEIGHT - 30, x + 128, HEIGHT - 13), outline=rgba(color, 170), width=1)
        fill_w = int(126 * max(0.0, min(1.0, (t - start) / max(0.1, end - start)))) if active else (126 if t >= end else 0)
        if fill_w:
            draw.rectangle((x + 1, HEIGHT - 29, x + 1 + fill_w, HEIGHT - 14), fill=rgba(color, 70))
        draw_text(draw, (x + 8, HEIGHT - 30), name, FONT_MICRO, color, 230)
        x += 148

    draw_text(draw, (850, HEIGHT - 30), "2400,N,8,1  ANSI  //  parody demo tape", FONT_TINY, CYAN, 210)


def draw_terminal(draw: ImageDraw.ImageDraw, t: float) -> None:
    lines, current = visible_screen(max(0.0, t - INTRO_BLACK))
    draw.rounded_rectangle((42, 66, WIDTH - 42, HEIGHT - 54), radius=7, fill=rgba((0, 11, 8), 238), outline=rgba(GREEN_DIM, 190), width=2)

    y = TOP
    for line in lines:
        clipped = line[:COLS]
        draw_text(draw, (LEFT + jitter(t, y), y), clipped, FONT_TERM, line_color(clipped), 238)
        y += LINE_H

    cursor_x = LEFT
    cursor_y = min(y + 3, TOP + (ROWS - 1) * LINE_H + 3)
    if current:
        clipped = current[:COLS]
        draw_text(draw, (LEFT + jitter(t, y), y), clipped, FONT_TERM, line_color(clipped, True), 248)
        cursor_x = LEFT + min(len(clipped), COLS) * CHAR_W
        cursor_y = y + 3

    if int(t * 2.5) % 2 == 0:
        draw.rectangle((cursor_x, cursor_y, cursor_x + 13, cursor_y + 19), fill=rgba(AMBER_HOT, 210))


def jitter(t: float, y: int) -> int:
    if int(t * 15 + y) % 31 == 0:
        return random.Random(int(t * 1000) + y).choice((-1, 1))
    return 0


def draw_ruler_noise(draw: ImageDraw.ImageDraw, t: float) -> None:
    if t < 5.2 or t > 8.2:
        return
    rng = random.Random(1900 + int(t * FPS))
    for _ in range(10):
        y = rng.randint(96, HEIGHT - 112)
        x = rng.randint(44, WIDTH - 260)
        w = rng.randint(40, 240)
        draw.line((x, y, x + w, y), fill=rgba(AMBER if rng.random() > 0.5 else CYAN, rng.randint(35, 95)), width=1)
    if int(t * 7) % 2 == 0:
        draw_text(draw, (800, 610), "audible handshake", FONT_TINY, AMBER, 185)


def apply_screen_effects(img: Image.Image, frame: int, t: float) -> Image.Image:
    draw = ImageDraw.Draw(img, "RGBA")
    for y in range(0, HEIGHT, 3):
        draw.line((0, y, WIDTH, y), fill=(0, 0, 0, 70), width=1)
    for y in range(1, HEIGHT, 17):
        draw.line((0, y, WIDTH, y), fill=rgba(GREEN, 3), width=1)

    rng = random.Random(7713 + frame)
    for _ in range(90):
        x = rng.randint(0, WIDTH - 1)
        y = rng.randint(0, HEIGHT - 1)
        draw.point((x, y), fill=rgba(WHITE, rng.randint(5, 18)))

    hot = any(start <= t <= end for start, end in ((6.0, 7.6), (25.0, 27.6), (38.0, 39.2)))
    if hot:
        out = img.copy()
        od = ImageDraw.Draw(out, "RGBA")
        for _ in range(12):
            y = rng.randint(70, HEIGHT - 68)
            h = rng.randint(2, 12)
            dx = rng.randint(-34, 34)
            crop = out.crop((42, y, WIDTH - 42, min(HEIGHT, y + h)))
            out.paste(crop, (42 + dx, y))
            od.rectangle((42, y, WIDTH - 42, y + 1), fill=rgba(MAGENTA if rng.random() < 0.45 else CYAN, 80))
        img = out

    glow = img.filter(ImageFilter.GaussianBlur(radius=1.1))
    img = Image.blend(img, glow, 0.16)

    shade = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade, "RGBA")
    sd.rectangle((0, 0, WIDTH, HEIGHT), outline=rgba((0, 0, 0), 150), width=24)
    sd.ellipse((-140, -90, WIDTH + 140, HEIGHT + 120), outline=rgba(GREEN_DIM, 45), width=2)
    return Image.alpha_composite(img, shade)


def render_frame(frame: int) -> Image.Image:
    t = frame / FPS
    img = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
    if t < INTRO_BLACK:
        return flatten(img)

    draw = ImageDraw.Draw(img, "RGBA")
    draw_header(draw, t)
    draw_terminal(draw, t)
    draw_ruler_noise(draw, t)
    draw_footer(draw, t - INTRO_BLACK)

    scene_t = t - INTRO_BLACK
    if 41.5 < scene_t:
        pulse = 120 + int(65 * math.sin(t * 9))
        draw_text(draw, (353, 286), "R/MASTERHACKER", FONT_BIG, MAGENTA, pulse)
        draw_text(draw, (438, 357), "OWNED BY IRONY", FONT_TITLE, AMBER_HOT, min(255, pulse + 40))

    img = apply_screen_effects(img, frame, scene_t)
    fade = min(1.0, scene_t / 1.0)
    if fade < 1.0:
        black = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
        img = Image.blend(black, img, fade)
    return flatten(img)


def flatten(img: Image.Image) -> Image.Image:
    base = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
    return Image.alpha_composite(base, img).convert("RGB")


def render() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("frame_*.png"):
        old.unlink()

    for frame in range(FRAME_COUNT):
        render_frame(frame).save(OUT_DIR / f"frame_{frame:05d}.png", optimize=False)
        if frame % FPS == 0:
            print(f"rendered {frame // FPS:02d}s / {int(DURATION)}s", flush=True)
    print(f"frames: {OUT_DIR}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run:
        last = max((event.start + len(event.text) / event.speed) for event in EVENTS if not event.clear)
        print(f"scripted terminal time: {last:.2f}s")
        print(f"video duration: {DURATION:.2f}s")
        return
    render()


if __name__ == "__main__":
    main()
