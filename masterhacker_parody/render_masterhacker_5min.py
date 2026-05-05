#!/usr/bin/env python3
"""Render a 5-minute staged r/masterhacker parody terminal capture."""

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
DURATION = 300.0
FRAME_COUNT = int(FPS * DURATION)
INTRO_BLACK = 0.75
OUT_DIR = Path("/tmp/masterhacker_5min_frames")

BG = (0, 5, 4)
SCREEN = (0, 13, 9)
GREEN = (78, 244, 131)
GREEN_DIM = (23, 111, 63)
GREEN_DARK = (6, 45, 29)
AMBER = (233, 176, 83)
CYAN = (90, 215, 220)
RED = (244, 92, 82)
WHITE = (211, 242, 217)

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
FONT_SMALL = load_font(16)
FONT_TERM = load_font(24)
FONT_BIG = load_font(38)
FONT_END = load_font(70)

LEFT = 70
TOP = 78
COLS = 82
ROWS = 21
CHAR_W = 14
LINE_H = 27
DEFAULT_SPEED = 27.0
SPEED_SCALE = 1.12
PAUSE_SCALE = 2.05
TODAY = datetime(1983, 5, 4, 23, 48, 12)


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
        ("A>DATE", 0.60, 34),
        ("Current date is WED 05-04-1983", 0.95, 34),
        ("A>TIME", 0.50, 34),
        ("Current time is 23:48:12.42", 1.05, 34),
        ("A>TYPE MASTERS.TXT", 0.75, 34),
        ("r/masterhacker BBS      555-0189   2400 8N1", 0.65, 35),
        ("r/masterhacker IRCNET   555-0190   VIA BBS GATE", 0.60, 35),
        ("r/masterhacker FTP      555-0191   ANON DROP", 0.95, 35),
        ("A>QMODEM", 0.45, 34),
        ("QMODEM 4.2  DOS TERMINAL  2400,N,8,1", 0.55, 35),
        ("ATZ", 0.40, 32),
        ("OK", 0.35, 32),
        ("AT&F E1 V1 X4 M1 L2", 0.45, 32),
        ("OK", 0.35, 32),
        ("ATDT5550189", 2.20, 25),
        ("RING", 0.70, 24),
        ("CONNECT 2400", 1.10, 24),
        ("[carrier locked - ansi bbs gateway ready]", 1.20, 35),
        (None, 1.00, None),
        ("r/masterhacker BBS  v2.6  NODE 03", 0.70, 35),
        ("DATE: 1983-05-04  SYSOP: AUTO-MOD  USERS: 13", 0.65, 35),
        ("HANDLE: MASTERHACKER", 0.55, 35),
        ("PASSWORD: ************", 0.85, 35),
        ("ACCESS: USER", 0.55, 35),
        ("LAST CALL: 1983-05-04 21:09:18 FROM dialup-0555-0189", 0.80, 35),
        ("MAIN> READ MOTD", 0.45, 35),
        ("MOTD: midnight ops only. log everything. trust nobody.", 0.95, 35),
        ("MAIN> LIST", 0.45, 35),
        ("1 MESSAGE BASE   2 FILES   3 IRC-GATE   4 LOGOFF", 0.95, 35),
        ("MAIN> 3", 0.55, 35),
        ("IRC-GATE: dialing internal bridge to irc.masterhacker.bbs", 0.95, 35),
        (None, 0.85, None),
        ("*** Connecting to irc.masterhacker.bbs:6667", 0.70, 34),
        ("*** Looking up your extremely elite hostname", 0.65, 34),
        ("*** Found: dialup-0555-0189.local", 0.65, 34),
        ("NICK MASTERHACKER", 0.50, 34),
        ("USER mh 0 * :r/masterhacker field operator", 0.70, 34),
        (":server 001 MASTERHACKER :Welcome to r/masterhacker IRC", 0.80, 36),
        ("JOIN #masterhacker", 0.60, 36),
        (":ChanServ MODE #masterhacker +nt", 0.55, 36),
        (":ChanServ TOPIC #masterhacker :post screenshots or it did not happen", 0.80, 36),
        (":server 353 MASTERHACKER = #masterhacker :@AutoMod BBSBot ascii_wizard xX_n00b_Xx", 1.10, 36),
        ("WHOIS AutoMod", 0.55, 36),
        (":server 311 MASTERHACKER AutoMod services masterhacker.bbs * :channel service", 0.95, 36),
        ("PRIVMSG ChanServ :STATUS #masterhacker MASTERHACKER", 0.70, 36),
        (":ChanServ NOTICE MASTERHACKER :status 0 - normal user", 0.95, 36),
        ("LOAD 1337_PAYLOAD /CHANOPS /MODEMFAST", 0.70, 35),
        ("STATUS: LOADING 1337 PAYLOAD", 0.85, 35),
        ("STATUS: EXPLOITING IN PROGRESS", 0.90, 35),
        ("MAIN> /BBSAUTH #masterhacker MASTERHACKER", 0.75, 36),
        ("BBS-GATE: checking local founder token BBS-089", 1.05, 36),
        ("BBS-GATE: token accepted / operator link granted", 1.20, 36),
        ("PRIVMSG ChanServ :OP #masterhacker MASTERHACKER", 0.80, 36),
        (":ChanServ NOTICE MASTERHACKER :founder token matched BBS-089", 0.95, 36),
        (":ChanServ MODE #masterhacker +o MASTERHACKER", 1.10, 36),
        ("MODE #masterhacker +m", 0.85, 36),
        (":MASTERHACKER MODE #masterhacker +m", 0.75, 36),
        (":AutoMod PRIVMSG #masterhacker :uh, who gave the modem ops?", 1.05, 36),
        ("KICK #masterhacker xX_n00b_Xx :buffering your own montage", 1.20, 35),
        (":MASTERHACKER KICK #masterhacker xX_n00b_Xx :buffering your own montage", 0.95, 36),
        ("KICK #masterhacker ascii_wizard :reboot and return cooler", 1.20, 35),
        (":MASTERHACKER KICK #masterhacker ascii_wizard :reboot and return cooler", 0.95, 36),
        ("KICK #masterhacker BBSBot :too many beep boops", 1.20, 35),
        (":MASTERHACKER KICK #masterhacker BBSBot :too many beep boops", 0.95, 36),
        ("TOPIC #masterhacker :HACKED BY TODAY'S DATE 1983-05-04", 1.10, 36),
        (":MASTERHACKER TOPIC #masterhacker :HACKED BY TODAY'S DATE 1983-05-04", 1.35, 36),
        ("MODE #masterhacker -m", 0.85, 36),
        ("MODE #masterhacker +o AutoMod", 0.90, 36),
        ("PRIVMSG #masterhacker :ops restored. this was the bit.", 1.45, 36),
        (None, 0.85, None),
        ("A>FTP ftp.masterhacker.bbs", 0.70, 34),
        ("Connected to ftp.masterhacker.bbs.", 0.60, 34),
        ("220 r/masterhacker FTP ready - private archive online", 0.75, 35),
        ("Name: MASTERHACKER", 0.45, 35),
        ("331 Password required", 0.45, 35),
        ("Password: ************", 0.70, 35),
        ("230 Logged in. Current directory: /pub/masterhacker", 0.75, 35),
        ("ftp> pwd", 0.45, 35),
        ("257 \"/pub/masterhacker\" is current directory", 0.60, 35),
        ("ftp> put OWNED_BY_DATE.TXT", 0.65, 35),
        ("150 Opening BINARY mode data connection", 0.55, 35),
        ("226 Transfer complete: 00000420 bytes", 0.75, 35),
        ("ftp> quote SITE NOTE 'owned by 2400 baud'", 0.90, 35),
        ("200 NOTE stored for the sysop", 0.80, 35),
        ("ftp> bye", 0.55, 35),
        ("221 Goodbye.", 1.15, 35),
        (None, 0.85, None),
        ("FINAL STATUS", 0.85, 34),
        ("r/masterhacker: 0WNED", 1.45, 34),
        ("DATE: MON 1983-05-04", 1.35, 34),
        ("A>LOGOFF", 0.95, 34),
        ("NO CARRIER", 8.00, 28),
    ]

    events: list[Event] = []
    now = 0.0
    for line, pause, speed in raw:
        if line is None:
            events.append(Event(now, clear=True))
            now += pause * PAUSE_SCALE
            continue
        text = str(line)
        actual_speed = float(speed or DEFAULT_SPEED) * SPEED_SCALE
        events.append(Event(now, text, speed=actual_speed))
        now += len(text) / actual_speed + pause * PAUSE_SCALE
    return events


EVENTS = build_events()


def line_color(line: str, current: bool = False) -> tuple[int, int, int]:
    upper = line.upper()
    if upper.startswith("A>") or upper.startswith("MAIN>") or upper.startswith("FTP>"):
        return AMBER if not current else WHITE
    if upper.startswith("***") or upper.startswith(":SERVER") or upper.startswith(":CHANSERV"):
        return CYAN
    if "KICK #MASTERHACKER" in upper or "NO CARRIER" in upper:
        return RED
    if "DATE STAMP" in upper or "HACKED BY" in upper:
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


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    y: int,
    value: str,
    font: ImageFont.ImageFont,
    color: tuple[int, int, int],
    alpha: int = 235,
) -> None:
    bbox = draw.textbbox((0, 0), value, font=font)
    text_width = bbox[2] - bbox[0]
    draw_text(draw, ((WIDTH - text_width) // 2, y), value, font, color, alpha)


def draw_header(draw: ImageDraw.ImageDraw, t: float) -> None:
    clock = TODAY + timedelta(seconds=t)
    draw.rectangle((0, 0, WIDTH, 58), fill=rgba((0, 18, 13), 244))
    draw.rectangle((0, 57, WIDTH, 58), fill=rgba(GREEN_DIM, 115))
    draw_text(draw, (34, 18), "IBM 8080 // MS-DOS 1.00 // R/MASTERHACKER FIELD TERMINAL", FONT_SMALL, AMBER, 235)
    draw_text(draw, (610, 18), "REMOTE SESSION", FONT_SMALL, CYAN, 220)
    draw_text(draw, (835, 18), clock.strftime("%a %m-%d-%Y  %H:%M:%S"), FONT_SMALL, GREEN, 230)
    draw_text(draw, (1168, 18), "CD:ON" if t > 15 else "AA:ON", FONT_SMALL, AMBER, 220)


def draw_footer(draw: ImageDraw.ImageDraw, t: float) -> None:
    draw.rectangle((0, HEIGHT - 43, WIDTH, HEIGHT), fill=rgba((0, 17, 12), 238))
    draw.rectangle((0, HEIGHT - 43, WIDTH, HEIGHT - 42), fill=rgba(GREEN_DARK, 180))
    phases = [
        ("MODEM", 0.0, 75.0),
        ("BBS", 75.0, 145.0),
        ("IRC", 145.0, 230.0),
        ("FTP", 230.0, 280.0),
        ("LOGOFF", 280.0, 300.0),
    ]
    x = 42
    for name, start, end in phases:
        active = start <= t < end
        done = t >= end
        color = AMBER if active else (GREEN_DIM if done else GREEN_DARK)
        draw.rectangle((x, HEIGHT - 29, x + 128, HEIGHT - 14), outline=rgba(color, 160), width=1)
        if active or done:
            ratio = 1.0 if done else max(0.0, min(1.0, (t - start) / max(0.1, end - start)))
            draw.rectangle((x + 1, HEIGHT - 28, x + 1 + int(126 * ratio), HEIGHT - 15), fill=rgba(color, 65))
        draw_text(draw, (x + 8, HEIGHT - 30), name, FONT_MICRO, color, 220)
        x += 148
    draw_text(draw, (864, HEIGHT - 30), "8080/TTY  2400,N,8,1  remote session log", FONT_MICRO, CYAN, 200)


def draw_terminal(draw: ImageDraw.ImageDraw, t: float) -> None:
    lines, current = visible_screen(max(0.0, t - INTRO_BLACK))
    draw.rounded_rectangle(
        (42, 66, WIDTH - 42, HEIGHT - 54),
        radius=5,
        fill=rgba(SCREEN, 246),
        outline=rgba(GREEN_DARK, 210),
        width=2,
    )

    y = TOP
    for line in lines:
        clipped = line[:COLS]
        draw_text(draw, (LEFT, y), clipped, FONT_TERM, line_color(clipped), 238)
        y += LINE_H

    cursor_x = LEFT
    cursor_y = min(y + 4, TOP + (ROWS - 1) * LINE_H + 4)
    if current:
        clipped = current[:COLS]
        draw_text(draw, (LEFT, y), clipped, FONT_TERM, line_color(clipped, True), 246)
        cursor_x = LEFT + min(len(clipped), COLS) * CHAR_W
        cursor_y = y + 4

    if int(t * 1.8) % 2 == 0:
        draw.rectangle((cursor_x, cursor_y, cursor_x + 13, cursor_y + 19), fill=rgba(WHITE, 205))


def draw_modem_noise(draw: ImageDraw.ImageDraw, t: float) -> None:
    scene_t = t - INTRO_BLACK
    if not 10.5 < scene_t < 17.8:
        return
    rng = random.Random(4300 + int(t * FPS))
    for _ in range(7):
        x = rng.randint(620, WIDTH - 180)
        y = rng.randint(520, 620)
        w = rng.randint(20, 160)
        draw.line((x, y, x + w, y + rng.randint(-2, 2)), fill=rgba(CYAN, rng.randint(35, 70)), width=1)
    draw_text(draw, (860, 610), "modem handshake", FONT_MICRO, AMBER, 175)


def draw_timing_bar(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    width: int,
    label: str,
    progress: float,
    color: tuple[int, int, int],
) -> None:
    progress = max(0.0, min(1.0, progress))
    draw_text(draw, (x, y), label, FONT_SMALL, color, 230)
    draw.rectangle((x, y + 25, x + width, y + 45), outline=rgba(color, 170), width=1)
    fill_w = int((width - 4) * progress)
    if fill_w > 0:
        draw.rectangle((x + 2, y + 27, x + 2 + fill_w, y + 43), fill=rgba(color, 130))
    for tick in range(0, 11):
        tx = x + int(width * tick / 10)
        draw.line((tx, y + 47, tx, y + 52), fill=rgba(color, 90), width=1)
    pct = f"{int(progress * 100):03d}%"
    draw_text(draw, (x + width + 14, y + 25), pct, FONT_SMALL, color, 220)


def draw_payload_overlay(draw: ImageDraw.ImageDraw, scene_t: float) -> None:
    if not 50.5 <= scene_t <= 70.0:
        return

    x0, y0, x1, y1 = 735, 454, 1210, 622
    draw.rectangle((x0, y0, x1, y1), fill=rgba((0, 20, 14), 236), outline=rgba(AMBER, 175), width=2)
    draw_text(draw, (x0 + 18, y0 + 16), "PAYLOAD MONITOR", FONT_SMALL, AMBER, 232)
    draw_text(draw, (x0 + 270, y0 + 16), "chanops target", FONT_MICRO, CYAN, 190)

    load_progress = (scene_t - 50.7) / 8.2
    exploit_progress = (scene_t - 56.0) / 10.8
    draw_timing_bar(draw, x0 + 18, y0 + 48, 340, "LOADING 1337 PAYLOAD", load_progress, GREEN)
    draw_timing_bar(draw, x0 + 18, y0 + 105, 340, "EXPLOITING IN PROGRESS", exploit_progress, RED if exploit_progress < 1 else AMBER)

    if scene_t > 66.0:
        draw_text(draw, (x0 + 18, y1 - 24), "result: cinematic access granted", FONT_MICRO, CYAN, 215)


def apply_screen_effects(img: Image.Image, frame: int, t: float) -> Image.Image:
    # No CRT scanlines: only faint bloom, edge falloff, and tiny dust/noise.
    rng = random.Random(9001 + frame)
    draw = ImageDraw.Draw(img, "RGBA")
    for _ in range(34):
        x = rng.randint(0, WIDTH - 1)
        y = rng.randint(0, HEIGHT - 1)
        draw.point((x, y), fill=rgba(WHITE, rng.randint(3, 10)))

    glow = img.filter(ImageFilter.GaussianBlur(radius=0.65))
    img = Image.blend(img, glow, 0.10)

    shade = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade, "RGBA")
    sd.rectangle((0, 0, WIDTH, HEIGHT), outline=rgba((0, 0, 0), 135), width=20)
    if 76.0 < t < 80.0:
        sd.rectangle((42, 66, WIDTH - 42, HEIGHT - 54), outline=rgba(CYAN, 28), width=3)
    return Image.alpha_composite(img, shade)


def flatten(img: Image.Image) -> Image.Image:
    base = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
    return Image.alpha_composite(base, img).convert("RGB")


def render_frame(frame: int) -> Image.Image:
    t = frame / FPS
    img = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
    if t < INTRO_BLACK:
        return flatten(img)

    scene_t = t - INTRO_BLACK
    draw = ImageDraw.Draw(img, "RGBA")
    draw_header(draw, t)
    draw_terminal(draw, t)
    draw_modem_noise(draw, t)
    draw_payload_overlay(draw, scene_t)
    draw_footer(draw, t - INTRO_BLACK)

    if scene_t > 286.5:
        pulse = 150 + int(35 * math.sin(t * 4.0))
        draw_centered_text(draw, 285, "0WNED", FONT_END, GREEN, pulse)
        draw_centered_text(draw, 376, "r/masterhacker // 1983-05-04", FONT_TERM, AMBER, min(240, pulse + 40))

    img = apply_screen_effects(img, frame, scene_t)
    fade = min(1.0, scene_t / 1.15)
    if fade < 1.0:
        black = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
        img = Image.blend(black, img, fade)
    return flatten(img)


def render() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("frame_*.png"):
        old.unlink()

    for frame in range(FRAME_COUNT):
        render_frame(frame).save(OUT_DIR / f"frame_{frame:05d}.png", optimize=False)
        if frame % FPS == 0:
            print(f"rendered {frame // FPS:03d}s / {int(DURATION)}s", flush=True)
    print(f"frames: {OUT_DIR}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.dry_run:
        last = max(event.start + len(event.text) / event.speed for event in EVENTS if not event.clear)
        print(f"scripted terminal time: {last:.2f}s")
        print(f"video duration: {DURATION:.2f}s")
        return
    render()


if __name__ == "__main__":
    main()
