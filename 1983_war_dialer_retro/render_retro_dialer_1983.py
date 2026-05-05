#!/usr/bin/env python3
"""Render a restrained 1983 DOS/BBS terminal-capture parody."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 300.0
FRAME_COUNT = int(FPS * DURATION)
INTRO_BLACK = 0.8
OUT_DIR = Path("/tmp/war_dialer_1983_frames")

BG = (2, 4, 2)
GREEN = (78, 190, 104)
GREEN_DIM = (47, 128, 70)
GREEN_HOT = (126, 228, 150)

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


FONT = load_font(22)
FONT_SMALL = load_font(18)


COLS = 80
ROWS = 25
LEFT = 54
TOP = 48

CHAR_W = FONT.getbbox("W")[2]
CHAR_H = max(18, FONT.getbbox("M")[3] - FONT.getbbox("M")[1] + 8)

TYPED_SPEED = 9.0
PAUSE_SCALE = 1.35
TODAY = datetime(1983, 5, 4, 23, 48, 12)


@dataclass(frozen=True)
class Event:
    start: float
    text: str = ""
    mode: str = "typed"  # "typed", "instant", "clear"
    speed: float = TYPED_SPEED


def script() -> list[tuple[str, float, str, float | None]]:
    # Sparse, line-oriented timings are intentional. A real 1983 session had many waits.
    return [
        ("IBM Personal Computer DOS Version 2.00", 1.7, "instant", None),
        ("(C)Copyright IBM Corp 1981, 1982, 1983", 1.4, "instant", None),
        ("", 1.2, "typed", 10),
        ("C:\\>DATE", 0.8, "typed", 8),
        ("Current date is Wed  05-04-1983", 1.1, "instant", None),
        ("C:\\>TIME", 0.7, "typed", 8),
        ("Current time is 23:48:12.42", 1.1, "instant", None),
        ("", 1.4, "typed", 10),
        ("C:\\>DIR", 0.7, "typed", 9),
        (" Volume in drive C has no label", 0.8, "instant", None),
        (" Directory of C:\\", 0.8, "instant", None),
        ("COMMAND  COM    17664   03-08-83   12:00p", 0.55, "instant", None),
        ("PCTALK3  EXE    64256   11-12-82    8:14p", 0.55, "instant", None),
        ("KERMIT   EXE    83584   02-04-83    6:31p", 0.55, "instant", None),
        ("DIALSLOW BAS     3128   05-03-83   11:51p", 0.55, "instant", None),
        ("BBSLIST  TXT     1419   05-04-83    7:04p", 0.55, "instant", None),
        ("LOG      TXT        0   05-04-83   11:48p", 1.8, "instant", None),
        ("", 1.2, "typed", 10),
        ("C:\\>TYPE BBSLIST.TXT", 0.9, "typed", 8),
        ("W0  555-0100  555-0124  LOCAL EXCHANGE", 0.8, "instant", None),
        ("W1  555-0180  555-0204  NIGHT SWITCH", 0.8, "instant", None),
        ("NOTE: 300/1200 ONLY.  WAIT THREE RINGS.", 1.9, "instant", None),
        ("", 1.4, "typed", 10),
        ("C:\\>MODE COM1:1200,N,8,1,P", 0.9, "typed", 8),
        ("Status for device COM1:", 0.7, "instant", None),
        ("    Baud:            1200", 0.4, "instant", None),
        ("    Parity:          None", 0.4, "instant", None),
        ("    Data Bits:       8", 0.4, "instant", None),
        ("    Stop Bits:       1", 1.4, "instant", None),
        ("", 1.3, "typed", 10),
        ("C:\\>PCTALK3", 1.0, "typed", 8),
        ("\f", 1.3, "clear", None),
        ("PC-TALK III  -  IBM PC COMMUNICATIONS", 1.4, "instant", None),
        ("COM1  1200 BPS  8N1     CAPTURE: LOG.TXT", 1.2, "instant", None),
        ("", 1.0, "typed", 10),
        ("ATZ", 0.9, "typed", 11),
        ("OK", 0.9, "instant", None),
        ("ATE1Q0V1", 0.9, "typed", 10),
        ("OK", 0.8, "instant", None),
        ("ATM1L1", 0.8, "typed", 10),
        ("OK", 1.5, "instant", None),
        ("", 1.3, "typed", 10),
        ("C:\\>BASICA DIALSLOW.BAS", 1.0, "typed", 8),
        ("\f", 1.2, "clear", None),
        ("IBM Personal Computer BASIC  Version C1.10", 1.0, "instant", None),
        ("AUTO-DIAL 1200 BAUD     LIST: BBSLIST.TXT     LOG: LOG.TXT", 1.7, "instant", None),
        ("", 1.0, "typed", 10),
        ("W0 555-0100  RING  RING  RING        NO ANSWER", 1.0, "instant", None),
        ("W0 555-0101  BUSY", 0.9, "instant", None),
        ("W0 555-0102  VOICE", 0.9, "instant", None),
        ("W0 555-0103  RING  RING  RING        NO ANSWER", 1.0, "instant", None),
        ("W0 555-0104  BUSY", 0.8, "instant", None),
        ("W0 555-0105  RING  RING              NO ANSWER", 1.0, "instant", None),
        ("W0 555-0106  VOICE", 0.8, "instant", None),
        ("W0 555-0107  CARRIER                 300 BPS", 1.8, "instant", None),
        ("", 1.0, "typed", 10),
        ("ATDT5550107", 1.4, "typed", 8),
        ("CONNECT 300", 1.6, "instant", None),
        ("", 1.2, "typed", 10),
        ("CBBS/LOCAL   04-MAY-83   ONE USER ONLY", 1.3, "instant", None),
        ("NAME?", 0.8, "instant", None),
        ("GUEST", 0.9, "typed", 7),
        ("PASSWORD?", 0.8, "instant", None),
        ("GUEST", 1.1, "typed", 7),
        ("LAST CALL: 03-MAY-83  22:17", 1.2, "instant", None),
        ("", 0.8, "typed", 10),
        ("MAIN:  R)EAD  E)NTER  F)ILES  U)SERLOG  G)OODBYE", 1.8, "instant", None),
        ("F", 0.9, "typed", 7),
        ("FILES:  1 PUBLIC  2 CP/M  3 PC  4 BULLETINS", 1.2, "instant", None),
        ("4", 0.9, "typed", 7),
        ("BULLETINS", 0.8, "instant", None),
        ("BBSNUM   TXT      3K   LOCAL BOARDS", 0.7, "instant", None),
        ("MODEM    TXT      2K   SMARTMODEM NOTES", 0.7, "instant", None),
        ("SYSOP    TXT      1K   CALLBACK HOURS", 2.0, "instant", None),
        ("T", 0.9, "typed", 7),
        ("TYPE FILE NAME?", 0.7, "instant", None),
        ("BBSNUM.TXT", 1.0, "typed", 7),
        ("555-0118  RBBS-PC   1200  AFTER MIDNIGHT", 0.9, "instant", None),
        ("555-0190  MINI-11   1200  NO BANNER", 1.6, "instant", None),
        ("G", 0.9, "typed", 7),
        ("GOODBYE", 0.7, "instant", None),
        ("NO CARRIER", 2.0, "instant", None),
        ("", 1.8, "typed", 10),
        ("\f", 1.2, "clear", None),
        ("C:\\>KERMIT", 1.0, "typed", 8),
        ("MS-Kermit>", 0.8, "instant", None),
        ("SET LINE COM1", 0.8, "typed", 8),
        ("MS-Kermit>", 0.6, "instant", None),
        ("SET SPEED 1200", 0.8, "typed", 8),
        ("MS-Kermit>", 0.6, "instant", None),
        ("SET MODEM HAYES", 0.8, "typed", 8),
        ("MS-Kermit>", 0.7, "instant", None),
        ("DIAL 5550118", 1.0, "typed", 8),
        ("ATDT5550118", 1.3, "instant", None),
        ("CONNECT 1200", 1.7, "instant", None),
        ("", 1.0, "typed", 10),
        ("RBBS-PC 1.14", 1.0, "instant", None),
        ("NIGHT EXCHANGE BOARD", 0.9, "instant", None),
        ("FIRST NAME?", 0.7, "instant", None),
        ("SAM", 0.8, "typed", 7),
        ("LAST NAME?", 0.7, "instant", None),
        ("LOWELL", 0.9, "typed", 7),
        ("PASSWORD?", 0.7, "instant", None),
        ("LOWELL", 1.0, "typed", 7),
        ("SECURITY LEVEL 2", 0.9, "instant", None),
        ("", 0.8, "typed", 10),
        ("RBBS> ?", 0.8, "typed", 7),
        ("C  CONFERENCES    F  FILES    M  MAIL    G  GOODBYE", 1.1, "instant", None),
        ("RBBS> F", 0.9, "typed", 7),
        ("FILE AREAS:  1 PUBLIC  2 DOS  3 USER UPLOADS", 1.1, "instant", None),
        ("RBBS> 3", 0.9, "typed", 7),
        ("UPLOADS", 0.7, "instant", None),
        ("CALLBACK LST      1K", 0.6, "instant", None),
        ("HOSTMODE TXT      2K", 0.6, "instant", None),
        ("ROUTES   LST      4K", 1.2, "instant", None),
        ("RBBS> D ROUTES.LST", 1.0, "typed", 7),
        ("XMODEM SEND READY", 1.0, "instant", None),
        ("BLOCK 001  ACK", 0.8, "instant", None),
        ("BLOCK 002  ACK", 0.8, "instant", None),
        ("BLOCK 003  ACK", 0.8, "instant", None),
        ("BLOCK 004  ACK", 1.3, "instant", None),
        ("TRANSFER COMPLETE", 1.7, "instant", None),
        ("RBBS> T HOSTMODE.TXT", 1.0, "typed", 7),
        ("REMOTE SYSOP CHAT: ALT-S FROM LOCAL CONSOLE ONLY", 0.9, "instant", None),
        ("CALLBACK LIST MOVED TO CALLBACK.LST", 0.9, "instant", None),
        ("NO PUBLIC SYSOP COMMANDS", 1.8, "instant", None),
        ("RBBS> G", 0.9, "typed", 7),
        ("THANK YOU FOR CALLING", 0.8, "instant", None),
        ("NO CARRIER", 2.0, "instant", None),
        ("", 1.6, "typed", 10),
        ("\f", 1.2, "clear", None),
        ("C:\\>PCTALK3", 0.9, "typed", 8),
        ("PC-TALK III  CAPTURE RESUMED", 1.1, "instant", None),
        ("ATDT5550190", 1.4, "typed", 8),
        ("CONNECT 1200", 1.8, "instant", None),
        ("", 1.0, "typed", 10),
        ("MINI-11/34  DIAL-IN LINE 2", 1.1, "instant", None),
        ("USERNAME:", 0.8, "instant", None),
        ("GUEST", 0.9, "typed", 7),
        ("PASSWORD:", 0.8, "instant", None),
        ("GUEST", 1.0, "typed", 7),
        ("WELCOME TO PUBLIC ACCOUNT", 1.0, "instant", None),
        (".DIR", 0.9, "typed", 7),
        ("PUBLIC.DOC;1       PHONE.DIR;2       NOTICE.TXT;1", 0.9, "instant", None),
        ("LOGMAIL.TXT;1      KERMIT.BIN;1      README.1ST;1", 1.4, "instant", None),
        (".TYPE PHONE.DIR", 1.0, "typed", 7),
        ("555-0202  MAINT LINE  300  CALL AFTER 0100", 0.9, "instant", None),
        ("555-0203  FIDO TEST   1200 MAIL HOUR", 1.6, "instant", None),
        (".LOGOUT", 0.9, "typed", 7),
        ("NO CARRIER", 2.0, "instant", None),
        ("", 1.8, "typed", 10),
        ("\f", 1.4, "clear", None),
        ("C:\\>TYPE LOG.TXT", 1.0, "typed", 8),
        ("04-MAY-83  23:50  555-0107  CARRIER 300   CBBS/LOCAL", 1.0, "instant", None),
        ("04-MAY-83  23:54  555-0118  CARRIER 1200  RBBS-PC", 1.0, "instant", None),
        ("04-MAY-83  23:58  555-0190  CARRIER 1200  MINI-11/34", 1.0, "instant", None),
        ("04-MAY-83  23:59  ROUTES.LST SAVED BY XMODEM", 1.0, "instant", None),
        ("04-MAY-83  23:59  PHONE.DIR CAPTURED", 1.0, "instant", None),
        ("", 1.4, "typed", 10),
        ("C:\\>COPY LOG.TXT A:", 1.1, "typed", 8),
        ("        1 File(s) copied", 1.6, "instant", None),
        ("", 1.4, "typed", 10),
        ("C:\\>", 36.0, "typed", 8),
    ]


def build_events() -> list[Event]:
    events: list[Event] = []
    now = 0.0

    for text, pause, mode, speed in script():
        if text == "":
            now += float(pause) * PAUSE_SCALE
            continue
        events.append(Event(now, text=text, mode=mode, speed=float(speed or TYPED_SPEED)))
        if mode == "typed":
            now += len(text) / (float(speed or TYPED_SPEED))
        now += float(pause) * PAUSE_SCALE

    return events


EVENTS = build_events()


def rgba(color: tuple[int, int, int], alpha: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], alpha


def draw_text(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    value: str,
    font: ImageFont.ImageFont,
    color: tuple[int, int, int],
    alpha: int = 230,
) -> None:
    if not value:
        return
    draw.text(xy, value, font=font, fill=rgba(color, alpha))


def wrap_lines(value: str, width: int) -> list[str]:
    if value == "":
        return [""]
    return [value[i : i + width] for i in range(0, len(value), width)]


def visible_screen(t: float) -> tuple[list[str], int | None]:
    terminal_lines: list[str] = []
    active_line = None

    for event in EVENTS:
        if t < event.start:
            break

        if event.mode == "clear":
            terminal_lines.clear()
            continue

        if event.text == "":
            continue

        if event.mode == "instant":
            terminal_lines.extend(wrap_lines(event.text, COLS))
            continue

        chars = int((t - event.start) * event.speed)
        if chars <= 0:
            break

        if chars >= len(event.text):
            terminal_lines.extend(wrap_lines(event.text, COLS))
            continue

        # While typing, replace only the current line state and hold previous rows.
        terminal_lines.extend(wrap_lines(event.text[:chars], COLS))
        active_line = len(terminal_lines) - 1
        break

    visible_lines = terminal_lines[-ROWS:]

    if active_line is None:
        return visible_lines, None

    active_local = active_line - max(0, len(terminal_lines) - ROWS)
    if 0 <= active_local < len(visible_lines):
        return visible_lines, active_local
    return visible_lines, None


def draw_terminal(draw: ImageDraw.ImageDraw, t: float) -> None:
    lines, active_line = visible_screen(t)
    y = TOP

    usable_rows = ROWS
    visible_rows = lines[-usable_rows:]
    visible_active_line = None

    if active_line is not None:
        if active_line >= len(lines) - usable_rows:
            visible_active_line = active_line - max(0, len(lines) - usable_rows)

    for row_index, line in enumerate(visible_rows):
        if not line:
            y += CHAR_H
            continue
        color = GREEN_DIM
        if row_index == visible_active_line:
            color = GREEN
        draw_text(draw, (LEFT, y), line[:COLS], FONT, color, 220)
        y += CHAR_H

    if visible_rows and visible_active_line is not None:
        cursor_line = visible_rows[visible_active_line]
        cursor_x = LEFT + min(len(cursor_line), COLS) * CHAR_W
        cursor_y = TOP + CHAR_H * visible_active_line
        if int(t * 2.0) % 2 == 0:
            draw.rectangle(
                (cursor_x, cursor_y + 2, cursor_x + max(6, CHAR_W // 2), cursor_y + 14),
                fill=rgba(GREEN, 200),
            )


def draw_endcard(draw: ImageDraw.ImageDraw, t: float) -> None:
    return


def render_frame(frame: int) -> Image.Image:
    t = frame / FPS
    if t < INTRO_BLACK:
        return Image.new("RGB", (WIDTH, HEIGHT), BG)

    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img, "RGBA")
    draw_terminal(draw, t)

    return img


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.dry_run:
        last = max(
            e.start + (len(e.text) / e.speed if e.mode == "typed" else 0.0)
            for e in EVENTS
        )
        print(f"script complete: {last:.2f}s")
        print(f"planned duration: {DURATION:.2f}s")
        return

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("frame_*.png"):
        old.unlink()

    for frame in range(FRAME_COUNT):
        render_frame(frame).save(OUT_DIR / f"frame_{frame:05d}.png", optimize=False)
        if frame % FPS == 0:
            print(f"rendered {frame // FPS:03d}s / {int(DURATION)}s")


if __name__ == "__main__":
    main()
