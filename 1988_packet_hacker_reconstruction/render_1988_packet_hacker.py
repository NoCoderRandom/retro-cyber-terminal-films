#!/usr/bin/env python3
"""Render a 1988 terminal-capture historical reconstruction."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 330.0
FRAME_COUNT = int(FPS * DURATION)
OUT_DIR = Path("/tmp/packet_hacker_1988_frames")

BG = (0, 0, 0)
GREEN = (92, 204, 112)
DIM = (52, 132, 67)
HOT = (142, 240, 156)
AMBER = (218, 171, 70)
WHITE = (180, 214, 180)

FONT_PATHS = (
    "/usr/share/fonts/truetype/noto/NotoSansMono-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "/usr/share/fonts/opentype/urw-base35/NimbusMonoPS-Regular.otf",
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
LEFT = 44
TOP = 40
CHAR_W = FONT.getbbox("W")[2]
CHAR_H = max(24, FONT.getbbox("M")[3] - FONT.getbbox("M")[1] + 9)
TYPED_SPEED = 8.0


@dataclass(frozen=True)
class Event:
    start: float
    text: str = ""
    mode: str = "typed"  # typed, instant, append_typed, append_instant, clear
    speed: float = TYPED_SPEED


def build_events() -> list[Event]:
    events: list[Event] = []
    t = 1.0

    def add(text: str, pause: float = 1.0, mode: str = "typed", speed: float = TYPED_SPEED) -> None:
        nonlocal t
        events.append(Event(t, text, mode, speed))
        if mode in {"typed", "append_typed"}:
            t += len(text) / max(speed, 1.0)
        t += pause

    def instant(text: str, pause: float = 1.0) -> None:
        add(text, pause, "instant")

    def append(text: str, pause: float = 1.0, speed: float = TYPED_SPEED) -> None:
        add(text, pause, "append_typed", speed)

    def wait(seconds: float) -> None:
        nonlocal t
        t += seconds

    def clear(pause: float = 0.8) -> None:
        nonlocal t
        events.append(Event(t, "\f", "clear", TYPED_SPEED))
        t += pause

    # DOS workstation and local communications tools.
    instant("IBM Personal Computer DOS Version 3.30", 1.4)
    instant("(C)Copyright IBM Corp 1981, 1987", 1.2)
    instant("", 0.9)
    add("C:\\>DATE", 0.7)
    instant("Current date is Thu  12-29-1988", 1.1)
    add("C:\\>TIME", 0.7)
    instant("Current time is 23:41:08.19", 1.2)
    instant("", 0.8)
    add("C:\\>MODE COM1:2400,N,8,1", 0.8)
    instant("Status for device COM1:", 0.5)
    instant("    Baud:            2400", 0.4)
    instant("    Parity:          None", 0.4)
    instant("    Data Bits:       8", 0.4)
    instant("    Stop Bits:       1", 1.3)
    add("C:\\>CD \\COMM", 0.7)
    add("C:\\COMM>DIR", 0.7)
    instant(" Volume in drive C is WD-20", 0.5)
    instant(" Directory of C:\\COMM", 0.7)
    instant("PROCOMM  EXE    95616   08-17-87   10:22p", 0.55)
    instant("PCPLUS   EXE   162304   11-04-87    9:10p", 0.55)
    instant("TELIX    EXE   177920   10-10-88   11:31p", 0.55)
    instant("KERMIT   EXE   101376   07-22-88    6:12p", 0.55)
    instant("WARDSCR  BAS     5012   12-28-88    1:44a", 0.55)
    instant("HOSTS    TXT     2137   12-29-88    8:05p", 0.55)
    instant("PCP      SLC     1049   12-29-88    9:38p", 1.4)
    add("C:\\COMM>TYPE HOSTS.TXT", 0.8)
    instant("LOCAL TELENET     555-0108   1200  7E1", 0.55)
    instant("PCPURSUIT ID      PCP0442    1200/2400 OUTDIAL", 0.55)
    instant("RIVER BBS         555-0188   2400  ANSI", 0.55)
    instant("CAMPUS SHELL      555-0196   2400  VT100", 0.55)
    instant("VAX PAD           714 614    VMS 5.0", 0.55)
    instant("UNIX GATE         192.0.2.44 4.3BSD FTP", 2.0)

    # A short, homemade wardialer pass. Keep it restrained and non-movie-like.
    clear()
    add("C:\\COMM>BASICA WARDSCR.BAS", 0.9)
    instant("IBM Personal Computer BASIC", 0.8)
    instant("DIAL LOG  2400,N,8,1  EXCHANGE 555-0180 TO 555-0204", 1.3)
    instant("", 0.5)
    instant("555-0180  BUSY", 0.65)
    instant("555-0181  VOICE", 0.65)
    instant("555-0182  RING  RING            NO ANSWER", 0.85)
    instant("555-0183  BUSY", 0.65)
    instant("555-0184  RING                  NO ANSWER", 0.85)
    instant("555-0185  VOICE", 0.65)
    instant("555-0186  CARRIER               1200", 1.2)
    instant("555-0187  NO DIAL TONE", 0.75)
    instant("555-0188  CARRIER               2400", 1.3)
    instant("555-0189  RING  RING            NO ANSWER", 0.9)
    instant("555-0190  BUSY", 0.65)
    instant("555-0191  VOICE", 0.65)
    instant("555-0192  CARRIER               300", 1.1)
    instant("555-0193  VOICE", 0.65)
    instant("555-0194  RING                  NO ANSWER", 0.85)
    instant("555-0195  BUSY", 0.65)
    instant("555-0196  CARRIER               2400", 1.5)
    add("SAVE \"CARRIERS.LOG\",A", 0.9)
    instant("Ok", 1.2)
    add("SYSTEM", 1.2)

    # Telenet / PC Pursuit. This is the core 1988 remote access section.
    clear()
    add("C:\\COMM>TELIX", 1.0)
    instant("Telix v3.10  -  DOS Telecommunications", 1.1)
    instant("COM1 1200 7E1   CAPTURE: CAP88.LOG", 0.9)
    instant("", 0.7)
    add("ATZ", 0.7, speed=9)
    instant("OK", 0.7)
    add("ATE0 V1 X4 S7=60 S11=55", 0.8, speed=9)
    instant("OK", 0.9)
    add("ATDT5550108", 1.1, speed=8)
    instant("CONNECT 1200", 1.7)
    instant("", 0.9)
    instant("TELENET", 0.8)
    instant("714 22B", 0.8)
    instant("", 0.3)
    instant("TERMINAL=", 0.3)
    append("VT100", 0.8, speed=7)
    instant("@", 0.6)
    add("FULL", 0.7, speed=7)
    instant("@", 0.6)
    add("STAT", 0.7, speed=7)
    instant("714 22B  1200 BAUD  EVEN PARITY", 1.2)
    instant("@", 0.6)
    add("MAIL", 0.8, speed=7)
    instant("USERNAME: ", 0.25)
    append("PHONES", 0.6, speed=7)
    instant("PASSWORD:", 0.9)
    instant("Telenet Dial-Up Locator", 0.8)
    instant("ENTER AREA CODE AND PREFIX", 0.5)
    instant("? ", 0.25)
    append("714 555", 0.8, speed=7)
    instant("LOCAL ACCESS: 555-0108  1200 7E1", 0.5)
    instant("NEAREST PC PURSUIT OUTDIALS: DIAL408/12  DIAL213/24", 1.6)
    instant("@", 0.6)
    add("D", 0.9, speed=7)
    instant("DISCONNECTED", 0.8)
    instant("@", 0.6)
    add("C DIAL408/12,PCP0442", 1.0, speed=7)
    instant("PASSWORD =", 1.0)
    instant("408/12 CONNECTED", 1.2)
    instant("HAYES 2400 BAUD OUTDIAL - SAN JOSE CA", 1.0)
    instant("OK", 0.8)
    add("ATDT5550188", 1.0, speed=8)
    instant("BUSY", 1.1)
    add("ATDT5550188", 1.0, speed=8)
    instant("CONNECT 2400", 1.7)
    wait(0.7)

    # BBS/text-file culture and file transfer.
    clear()
    instant("RIVER EXCHANGE BBS  29-DEC-88  2400/1200", 1.0)
    instant("ONE USER ONLINE     ANSI/VT100", 0.8)
    instant("FIRST NAME: ", 0.25)
    append("LEE", 0.55, speed=7)
    instant("LAST NAME: ", 0.25)
    append("STONE", 0.6, speed=7)
    instant("PASSWORD:", 0.9)
    instant("LAST CALL 28-DEC-88  02:14", 0.9)
    instant("", 0.4)
    instant("MAIN: M)ESSAGES  F)ILES  G)OODBYE", 0.8)
    instant("> ", 0.25)
    append("F", 0.6, speed=7)
    instant("FILE AREAS: 1 DOS  2 UNIX  3 PHREAK  4 PHRACK", 0.9)
    instant("AREA? ", 0.25)
    append("4", 0.6, speed=7)
    instant("PHRACK FILE AREA", 0.7)
    instant("P22_01.TXT   18K  PHRACK XXII INDEX", 0.45)
    instant("P22_04.TXT   48K  A NOVICE'S GUIDE TO HACKING", 0.45)
    instant("P22_05.TXT   35K  AN INDEPTH GUIDE IN HACKING UNIX", 0.45)
    instant("WORMREP.TXT  14K  INTERNET WORM REPORTS", 1.2)
    instant("> ", 0.25)
    append("D P22_04.TXT", 0.8, speed=7)
    instant("PROTOCOL? X)MODEM  Y)MODEM  Z)MODEM", 0.5)
    instant("? ", 0.2)
    append("X", 0.6, speed=7)
    instant("XMODEM SEND READY", 0.7)
    instant("BLOCK 001  ACK", 0.45)
    instant("BLOCK 002  ACK", 0.45)
    instant("BLOCK 003  ACK", 0.45)
    instant("BLOCK 004  ACK", 0.45)
    instant("BLOCK 005  ACK", 0.45)
    instant("TRANSFER COMPLETE", 1.0)
    instant("> ", 0.25)
    append("T WORMREP.TXT", 0.8, speed=7)
    instant("NOV 1988: INTERNET WORM USED BSD UNIX TRUST, FINGERD,", 0.9)
    instant("SENDMAIL DEBUG, RSH/REXEC, AND WEAK PASSWORDS.", 1.2)
    instant("DEC 1988: SPAN/VMS HI.COM MAIL INCIDENT REPORTED.", 1.2)
    instant("> ", 0.25)
    append("G", 0.7, speed=7)
    instant("GOODBYE", 0.7)
    instant("NO CARRIER", 1.7)

    # Dial a shell and show actual Unix commands used for reconnaissance.
    clear()
    add("ATDT5550196", 1.1, speed=8)
    instant("CONNECT 2400", 1.8)
    instant("", 0.6)
    instant("4.3 BSD UNIX (NETGATE)", 1.0)
    instant("login: ", 0.25)
    append("guest", 0.6, speed=7)
    instant("Password:", 1.0)
    instant("Login incorrect", 1.0)
    instant("login: ", 0.25)
    append("demo", 0.6, speed=7)
    instant("Password:", 1.0)
    instant("Last login: Thu Dec 29 21:33:02 from ttyd1", 0.8)
    instant("Sun 3/60  4.3BSD network utilities account", 1.0)
    instant("% ", 0.15)
    append("stty erase ^H", 0.6, speed=7)
    instant("% ", 0.15)
    append("who", 0.7, speed=7)
    instant("root     console Dec 29 09:12", 0.45)
    instant("demo     ttyd1   Dec 29 23:56", 0.45)
    instant("morgan   ttyp0   Dec 29 22:41 (192.0.2.17)", 1.0)
    instant("% ", 0.15)
    append("finger @192.0.2.31", 0.9, speed=7)
    instant("[192.0.2.31]", 0.35)
    instant("Login     Name              TTY Idle When", 0.35)
    instant("FIELD     Field Service     VTA2  1d  Dec 28 11:17", 0.35)
    instant("GUEST     Guest Account     TTA4      Dec 29 22:02", 0.35)
    instant("SYSTEM    System Manager    <not logged in>", 1.1)
    instant("% ", 0.15)
    append("whois NETLAB", 0.8, speed=7)
    instant("NETLAB (NETLAB-DOM)", 0.35)
    instant("   Netname:  EXAMPLE-RESEARCH-NET", 0.35)
    instant("   Address:  192.0.2.0", 0.35)
    instant("   Contact:  J. MORGAN  JM23", 1.1)
    # Unix shell: FTP and telnet are shown after dialing into a shell first.
    instant("% ", 0.15)
    append("ftp 192.0.2.44", 0.9, speed=7)
    instant("Connected to 192.0.2.44.", 0.55)
    instant("220 4.3BSD FTP server ready.", 0.55)
    instant("Name (192.0.2.44:demo): ", 0.25)
    append("anonymous", 0.6, speed=7)
    instant("331 Guest login ok, send ident as password.", 0.55)
    instant("Password:", 0.8)
    instant("230 Guest login ok, access restrictions apply.", 0.7)
    instant("ftp> ", 0.15)
    append("pwd", 0.5, speed=7)
    instant("257 \"/pub\" is current directory.", 0.5)
    instant("ftp> ", 0.15)
    append("ls", 0.5, speed=7)
    instant("README", 0.3)
    instant("security-notes.88", 0.3)
    instant("kermit", 0.3)
    instant("unix-c", 0.7)
    instant("ftp> ", 0.15)
    append("get security-notes.88", 0.8, speed=7)
    instant("200 PORT command successful.", 0.35)
    instant("150 Opening ASCII mode data connection.", 0.35)
    instant("226 Transfer complete.", 0.7)
    instant("ftp> ", 0.15)
    append("quit", 0.55, speed=7)
    instant("221 Goodbye.", 0.8)
    instant("% ", 0.15)
    append("cat security-notes.88", 0.8, speed=7)
    instant("Check for blank passwords, login-name passwords, and stale", 0.55)
    instant("demo accounts.  Do not trust .rhosts across dial-in lines.", 0.55)
    instant("Disable sendmail debug and patch fingerd on BSD hosts.", 1.0)
    instant("% ", 0.15)
    append("telnet 198.51.100.23 25", 0.85, speed=7)
    instant("Trying 198.51.100.23 ...", 0.5)
    instant("Connected to 198.51.100.23.", 0.45)
    instant("220 mail.example.test Sendmail ready", 0.65)
    instant("quit", 0.45)
    instant("221 mail.example.test closing connection", 0.75)
    instant("Connection closed by foreign host.", 0.9)
    instant("% ", 0.15)
    append("exit", 0.7, speed=7)
    instant("logout", 0.6)
    instant("NO CARRIER", 1.4)

    # VMS reached through a packet-network PAD, not direct DOS telnet.
    clear()
    add("C:\\COMM>MODE COM1:1200,E,7,1", 0.8)
    instant("Status for device COM1:", 0.45)
    instant("    Baud:            1200", 0.35)
    instant("    Parity:          Even", 0.35)
    instant("    Data Bits:       7", 0.35)
    instant("    Stop Bits:       1", 0.8)
    add("C:\\COMM>TELIX PCP", 0.9)
    instant("Telix v3.10  -  RUNNING PCP.SLC", 0.9)
    add("ATDT5550108", 1.0, speed=8)
    instant("CONNECT 1200", 1.4)
    instant("TERMINAL=", 0.25)
    append("VT100", 0.55, speed=7)
    instant("@", 0.45)
    add("C 714 614", 0.9, speed=7)
    instant("714 614 CONNECTED", 0.85)
    instant("", 0.35)
    instant("VAX/VMS Version V5.0", 0.75)
    instant("Username: ", 0.25)
    append("GUEST", 0.55, speed=7)
    instant("Password:", 0.9)
    instant("Welcome to VAX node NETLAB", 0.75)
    instant("    Last interactive login 29-DEC-1988 22:02", 0.8)
    instant("$ ", 0.15)
    append("SET TERMINAL/DEVICE_TYPE=VT100", 0.65, speed=7)
    instant("$ ", 0.15)
    append("SHOW USERS", 0.65, speed=7)
    instant("      VAX/VMS Interactive Users", 0.4)
    instant("      30-DEC-1988 00:11", 0.4)
    instant("  FIELD       VTA2:", 0.3)
    instant("  GUEST       TTA4:", 0.7)
    instant("$ ", 0.15)
    append("DIRECTORY", 0.65, speed=7)
    instant("", 0.2)
    instant("Directory USER:[GUEST]", 0.4)
    instant("LOGIN.COM;3        NOTICE.TXT;1       README.TXT;1", 0.4)
    instant("NETNOTES.TXT;2     PUBLIC.DIR;1", 0.55)
    instant("Total of 5 files.", 0.75)
    instant("$ ", 0.15)
    append("TYPE NOTICE.TXT", 0.65, speed=7)
    instant("Guest account: local commands only.", 0.5)
    instant("No operator privileges.  Report modem trouble to FIELD.", 0.65)
    instant("$ ", 0.15)
    append("TYPE NETNOTES.TXT", 0.65, speed=7)
    instant("Known dial-in classes: GUEST, FIELD, DECNET.", 0.5)
    instant("Old default passwords are being removed after worm reports.", 0.65)
    instant("$ ", 0.15)
    append("LOGOUT", 0.6, speed=7)
    instant("GUEST logged out at 30-DEC-1988  00:13:18.42", 0.6)
    instant("714 614 DISCONNECTED", 0.7)
    instant("@", 0.35)
    add("D", 0.55, speed=7)
    instant("DISCONNECTED", 0.85)

    # Final capture bookkeeping. Hold this screen for readability.
    clear()
    add("C:\\COMM>TYPE CARRIERS.LOG", 0.8)
    instant("555-0186  CARRIER  1200", 0.5)
    instant("555-0188  CARRIER  2400  RIVER EXCHANGE BBS", 0.5)
    instant("555-0192  CARRIER   300", 0.5)
    instant("555-0196  CARRIER  2400  CAMPUS SHELL", 1.0)
    add("C:\\COMM>COPY CAP88.LOG A:", 0.8)
    instant("        1 file(s) copied", 0.9)
    add("C:\\COMM>TIME", 0.6)
    instant("Current time is 00:21:44.07", 0.8)
    add("C:\\COMM>_", 14.0, speed=10)

    return events


def clamp_line(text: str) -> str:
    return text[:COLS]


def add_screen_line(lines: list[str], text: str) -> None:
    lines.append(clamp_line(text))
    if len(lines) > ROWS:
        del lines[: len(lines) - ROWS]


def screen_state(events: list[Event], now: float) -> tuple[list[str], bool]:
    lines: list[str] = []
    cursor = True

    for ev in events:
        if ev.start > now:
            break

        if ev.mode == "clear":
            lines.clear()
            continue

        if ev.mode == "instant":
            add_screen_line(lines, ev.text)
            continue

        if ev.mode == "append_instant":
            if not lines:
                add_screen_line(lines, ev.text)
            else:
                lines[-1] = clamp_line(lines[-1] + ev.text)
            continue

        if ev.mode in {"typed", "append_typed"}:
            chars = min(len(ev.text), max(0, int((now - ev.start) * ev.speed)))
            visible = ev.text[:chars]
            complete = chars >= len(ev.text)

            if ev.mode == "typed":
                add_screen_line(lines, visible)
            else:
                if not lines:
                    add_screen_line(lines, visible)
                else:
                    lines[-1] = clamp_line(lines[-1] + visible)

            if not complete:
                cursor = int(now * 2.0) % 2 == 0
                break

    return lines, cursor


def draw_frame(lines: list[str], cursor: bool, frame_index: int) -> Image.Image:
    img = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(img)

    # A very faint phosphor-style falloff, not scanlines.
    draw.rectangle((0, 0, WIDTH - 1, HEIGHT - 1), outline=(4, 10, 5))

    for row, line in enumerate(lines[-ROWS:]):
        y = TOP + row * CHAR_H
        color = GREEN
        if line.startswith("IBM ") or line.startswith("Telix") or line.startswith("NCSA"):
            color = WHITE
        elif line.startswith("TELENET") or "VAX/VMS" in line or "4.3 BSD" in line:
            color = AMBER
        elif line.startswith("BLOCK") or "ACK" in line:
            color = DIM
        draw.text((LEFT, y), line, font=FONT, fill=color)

    if cursor and lines:
        row = min(len(lines), ROWS) - 1
        col = min(len(lines[-1]), COLS - 1)
        x = LEFT + col * CHAR_W
        y = TOP + row * CHAR_H + 3
        draw.rectangle((x, y, x + CHAR_W - 2, y + CHAR_H - 5), fill=(70, 166, 86))

    # Tiny capture-time shimmer; it avoids a too-perfect flat render.
    if frame_index % 6 == 0:
        draw.point((18 + (frame_index * 37) % (WIDTH - 36), 18), fill=(7, 16, 8))

    return img


def render_frames(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    events = build_events()
    for idx in range(FRAME_COUNT):
        now = idx / FPS
        lines, cursor = screen_state(events, now)
        frame = draw_frame(lines, cursor, idx)
        frame.save(out_dir / f"frame_{idx:05d}.png", optimize=False)
        if idx and idx % (FPS * 30) == 0:
            print(f"rendered {idx // FPS:03d}s / {int(DURATION)}s")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = parser.parse_args()
    render_frames(args.out_dir)


if __name__ == "__main__":
    main()
