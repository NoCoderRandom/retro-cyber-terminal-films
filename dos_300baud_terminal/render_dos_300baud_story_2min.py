#!/usr/bin/env python3
"""Render a fictional 2-minute 1980s 300 baud terminal story."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 290
FRAME_COUNT = FPS * DURATION
INTRO_BLACK = 1.0
OUT_DIR = Path("/tmp/haxx0r_dos_300baud_story_frames")

BG = (0, 0, 0)
AMBER = (238, 167, 58)
AMBER_HOT = (255, 203, 96)
CURSOR = (255, 216, 112)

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

COLS = 80
ROWS = 24
CHAR_W = 14
LINE_H = 26
LEFT = 76
TOP = 52
BAUD_CHARS_PER_SECOND = 30.0
CHAT_CHARS_PER_SECOND = 10.0
PAUSE_SCALE = 1.0
MIN_READ_PAUSE = 0.55
LONG_LINE_READ_PAUSE = 1.20
BLANK_LINE_PAUSE = 0.85
CHAT_READ_PAUSE = 1.15
CUT_HOLD_SECONDS = 5.0
BLACK_AFTER_CUT = 0.75


@dataclass(frozen=True)
class Event:
    start: float
    text: str
    clear: bool = False
    speed: float = BAUD_CHARS_PER_SECOND
    prefix: str = ""
    actions: tuple[str, ...] = ()


CHAT_PREFIXES = ("CYBERPHR3AK3R> ", "MASTERHACKER> ")
CHAT_TYPING: dict[str, str] = {
    "u there on the 300 baud line?": "u tehre" + "\b" * 4 + "here on the 300 bauf" + "\b" + "d line?",
    "yeah. amber screen, z80 warm, disk drive angry.": "yeah. ambre" + "\b" * 2 + "er screen, z80 warm, disk drvie" + "\b" * 3 + "ive angry.",
    "i got a hayes clone and 64k. living in the future.": "i got a hayse" + "\b" * 2 + "es clone and 64k. living in the futuer" + "\b" * 2 + "re.",
    "did schoolnet. menu system older than the lunch meat.": "did scoolnet" + "\b" * 7 + "choolnet. menu system older than the lunch maet" + "\b" * 3 + "eat.",
    "lol. upload anything with xmodem?": "lol. upload anythign" + "\b" * 2 + "ng with xmodme" + "\b" * 2 + "em?",
    "nah. just read the weird memos and fixed my algebra vibe.": "nah. just read teh" + "\b" * 2 + "he weird memos and fixed my algerba" + "\b" * 4 + "ebra vibe.",
    "checksum or crc?": "checksjm" + "\b" * 2 + "um or crc?",
    "crc when the line noise gets spicy.": "crc when teh" + "\b" * 2 + "he line noise gets spciy" + "\b" * 3 + "icy.",
    "1200 baud is gonna change civilization.": "1200 baud is gonna change civiliztaion" + "\b" * 5 + "ation.",
    "someday we'll move whole pictures over the phone.": "someday we'll move whloe" + "\b" * 3 + "ole pictures over the phone.",
    "impossible. next you'll say computers have mice.": "impossible. next you'll say copmuters" + "\b" * 7 + "mputers have mice.",
    "mr rogers has a kazoo contingency plan.": "mr rogres" + "\b" * 3 + "ers has a kazoo contigency" + "\b" * 5 + "ngency plan.",
    "elite intel. save to floppy and label it TAXES.": "elite intel. save to flopyp" + "\b" * 2 + "py and label it TAXES.",
    "miss karenson wrote an infinite no-gum loop in basic.": "miss karenson wrote an infinte" + "\b" * 3 + "nite no-gum loop in basci" + "\b" * 2 + "ic.",
    "10 PRINT DISCIPLINE : 20 GOTO 10": "10 PRINT DISCIPLNE" + "\b" * 3 + "LINE : 20 GOTO 10",
    "line is getting crunchy. carrier might drop.": "line is getting cruchny" + "\b" * 4 + "nchy. carier" + "\b" * 3 + "rier might drop.",
    "stay phreaky. meet on this board after midnight.": "stay phreaky. meet on this boadr" + "\b" * 2 + "rd after midngiht" + "\b" * 4 + "ight.",
}


def apply_actions(actions: tuple[str, ...] | str) -> str:
    value = ""
    for action in actions:
        if action == "\b":
            value = value[:-1]
        else:
            value += action
    return value


def split_chat_line(line: str) -> tuple[str, str] | None:
    for prefix in CHAT_PREFIXES:
        if line.startswith(prefix):
            return prefix, line[len(prefix) :]
    return None


def typing_actions_for_message(message: str) -> tuple[str, ...]:
    script = CHAT_TYPING.get(message, message)
    if apply_actions(script) != message:
        raise ValueError(f"chat typing script does not resolve to final message: {message!r}")
    return tuple(script)


def read_pause_for_line(line: str, pause: float) -> float:
    if line == "":
        return max(pause, BLANK_LINE_PAUSE)
    value = max(pause * PAUSE_SCALE, MIN_READ_PAUSE)
    if len(line) > 45:
        value = max(value, LONG_LINE_READ_PAUSE)
    if line.startswith("ATDT"):
        value = max(value, pause)
    return value


def build_events() -> list[Event]:
    raw: list[str | tuple[str, float] | tuple[str, float, bool]] = [
        ("A>DATE", 0.25),
        ("Current date is Mon 05-04-1986", 0.75),
        ("A>TIME", 0.35),
        ("Current time is 22:47:09.12", 0.75),
        ("A>TYPE NUMBERS.TXT", 0.55),
        ("SCHOOL DATA CENTER      555-0113   300 8N1", 0.35),
        ("CITY LIBRARY CATALOG    555-0198   300 7E1", 0.35),
        ("RIVERSIDE CBBS          555-0177   300 8N1", 0.80),
        ("A>MEX", 0.40),
        ("MEX-80 V1.14", 0.50),
        ("MEX>SET PORT MODEM", 0.25),
        ("MEX>SET BAUD 300", 0.25),
        ("MEX>SET PARITY NONE", 0.25),
        ("MEX>TERM", 0.70),
        ("TERMINAL MODE.  ^] TO RETURN TO MEX.", 0.70),
        ("AT", 0.25),
        ("OK", 0.30),
        ("AT&F", 0.25),
        ("OK", 0.30),
        ("ATE1V1Q0", 0.25),
        ("OK", 0.30),
        ("ATX4&C1&D2", 0.25),
        ("OK", 0.30),
        ("ATM1L2", 0.25),
        ("OK", 0.30),
        ("ATS0=0", 0.25),
        ("OK", 0.50),
        ("ATDT5550113", 1.45),
        ("CONNECT 300", 0.70),
        ("", 0.35),
        ("SCHOOL DISTRICT DATA CENTER", 0.45),
        ("REMOTE PORT: 03  TERM: VT100  SPEED: 300", 0.45),
        ("LOGIN: MHACKER", 0.35),
        ("PASSWORD: ********", 0.70),
        ("WELCOME TO SCHOOLNET-80", 0.35),
        ("LAST LOGIN: 04-MAY-86 21:42", 0.60),
        ("", 0.35),
        ("SCHOOLNET> LIST", 0.20),
        ("1 STUDENT DIRECTORY", 0.20),
        ("2 GRADE POSTING", 0.20),
        ("3 FACULTY NOTES", 0.20),
        ("4 MAINTENANCE MEMOS", 0.20),
        ("5 QUIT", 0.45),
        ("SCHOOLNET> 2", 0.35),
        ("GRADE POSTING", 0.35),
        ("STUDENT ID: 0113", 0.30),
        ("NAME: MASTERHACKER", 0.25),
        ("ALGEBRA II       D+", 0.20),
        ("HISTORY          C-", 0.20),
        ("CHEMISTRY        B-", 0.20),
        ("COMPUTER LAB     A", 0.45),
        ("COMMAND: CHANGE ALGEBRA II A", 0.35),
        ("CONFIRM Y/N? Y", 0.45),
        ("WRITING RECORD...", 1.10),
        ("VERIFY OK", 0.35),
        ("SCHOOLNET> 3", 0.40),
        ("FACULTY NOTES", 0.35),
        ("SEARCH? ROGERS", 0.35),
        ("", 0.15),
        ("MEMO: PRINCIPAL MR. ROGERS", 0.20),
        ("- rehearses morning announcements in robot voice", 0.20),
        ("- ordered 900 feet of chalk by decimal point accident", 0.20),
        ("- emergency desk drawer contains one kazoo and two cookies", 0.20),
        ("- secret plan: replace detention with 'quiet jazz hour'", 0.55),
        ("SEARCH? KARENSON", 0.35),
        ("", 0.15),
        ("NOTE: MISS KARENSON", 0.20),
        ("- confiscated walkmans filed under 'audio research'", 0.20),
        ("- BASIC program: 10 PRINT \"NO GUM\" : GOTO 10", 0.20),
        ("- believes floppy disks get nervous near magnets", 0.20),
        ("- staff-room alias: THE OVERHEAD PROJECTOR QUEEN", 0.55),
        ("SCHOOLNET> 4", 0.35),
        ("MAINTENANCE MEMOS", 0.25),
        ("BELL SCHEDULE: 08:15 09:05 10:10 11:00 12:35", 0.15),
        ("CAFETERIA MENU: MYSTERY LOAF / GREEN GELATIN", 0.15),
        ("LIBRARY FINES: $0.00 AFTER MIDNIGHT BATCH JOB", 0.40),
        ("SCHOOLNET> QUIT", 0.45),
        ("LOGOFF COMPLETE", 0.35),
        ("NO CARRIER", 0.90),
        ("", 0.50, True),
        ("A>MEX", 0.25),
        ("MEX-80 V1.14", 0.30),
        ("MEX>SET BAUD 300", 0.25),
        ("MEX>TERM", 0.40),
        ("ATZ", 0.25),
        ("OK", 0.25),
        ("ATDT5550198", 1.25),
        ("CONNECT 300", 0.45),
        ("", 0.25),
        ("CITY LIBRARY CATALOG - NIGHT ACCESS", 0.35),
        ("TERM: ANSI OFF  SPEED: 300", 0.35),
        ("LOGIN: GUEST", 0.20),
        ("WELCOME GUEST", 0.35),
        ("LIB> FIND ROGERS", 0.20),
        ("1 MATCH: ROGERS, MR. - OVERDUE: HOW TO WIN AT CHESS", 0.20),
        ("2 MATCH: ROGERS, MR. - OVERDUE: LEADERSHIP BY KAZOO", 0.35),
        ("LIB> FIND KARENSON", 0.20),
        ("1 MATCH: KARENSON, MISS - OVERDUE: TEACH YOUR PET TURTLE BASIC", 0.20),
        ("LIB> QUIT", 0.25),
        ("NO CARRIER", 0.80),
        ("", 0.50, True),
        ("A>MEX", 0.20),
        ("MEX>TERM", 0.30),
        ("ATZ", 0.20),
        ("OK", 0.20),
        ("ATDT5550177", 1.20),
        ("CONNECT 300", 0.40),
        ("", 0.25),
        ("RIVERSIDE CBBS  300 BAUD  SYSOP: NIGHTOWL", 0.25),
        ("HANDLE? MASTERHACKER", 0.25),
        ("PASSWORD? ********", 0.30),
        ("1 NEW MESSAGE.  CHAT REQUEST FROM CYBERPHR3AK3R", 0.45),
        ("CHAT? Y", 0.25),
        ("", 0.20),
        ("*** CHAT MODE - /Q TO QUIT ***", 0.25),
        ("CYBERPHR3AK3R> u there on the 300 baud line?", 0.20),
        ("MASTERHACKER> yeah. amber screen, z80 warm, disk drive angry.", 0.20),
        ("CYBERPHR3AK3R> i got a hayes clone and 64k. living in the future.", 0.20),
        ("MASTERHACKER> did schoolnet. menu system older than the lunch meat.", 0.20),
        ("CYBERPHR3AK3R> lol. upload anything with xmodem?", 0.20),
        ("MASTERHACKER> nah. just read the weird memos and fixed my algebra vibe.", 0.20),
        ("CYBERPHR3AK3R> checksum or crc?", 0.20),
        ("MASTERHACKER> crc when the line noise gets spicy.", 0.20),
        ("CYBERPHR3AK3R> 1200 baud is gonna change civilization.", 0.20),
        ("MASTERHACKER> someday we'll move whole pictures over the phone.", 0.20),
        ("CYBERPHR3AK3R> impossible. next you'll say computers have mice.", 0.20),
        ("MASTERHACKER> mr rogers has a kazoo contingency plan.", 0.20),
        ("CYBERPHR3AK3R> elite intel. save to floppy and label it TAXES.", 0.20),
        ("MASTERHACKER> miss karenson wrote an infinite no-gum loop in basic.", 0.20),
        ("CYBERPHR3AK3R> 10 PRINT DISCIPLINE : 20 GOTO 10", 0.20),
        ("MASTERHACKER> line is getting crunchy. carrier might drop.", 0.20),
        ("CYBERPHR3AK3R> stay phreaky. meet on this board after midnight.", 0.20),
        ("MASTERHACKER> /Q", 0.25),
        ("LEFT CHAT MODE", 0.30),
        ("CBBS> LOGOFF", 0.30),
        ("BYE MASTERHACKER", 0.35),
        ("NO CARRIER", 0.65),
        ("", 0.40, True),
        ("A>DIR B:", 0.35),
        ("SCHOOL.LOG     12K", 0.20),
        ("CHAT.LOG       08K", 0.20),
        ("KAZOO.TXT      01K", 0.35),
        ("A>TYPE KAZOO.TXT", 0.30),
        ("MR ROGERS EMERGENCY KAZOO PLAN: CLASSIFIED BUT HARMLESS.", 0.35),
        ("A>_", 1.50),
    ]

    events: list[Event] = []
    now = 0.0
    for item in raw:
        if isinstance(item, str):
            line, pause, clear = item, 0.25, False
        elif len(item) == 2:
            line, pause = item
            clear = False
        else:
            line, pause, clear = item
        if clear:
            now += max(float(pause), CUT_HOLD_SECONDS)
            events.append(Event(now, "", clear=True, speed=BAUD_CHARS_PER_SECOND))
            now += BLACK_AFTER_CUT
            continue
        line = str(line)
        chat = split_chat_line(line)
        if chat:
            prefix, message = chat
            actions = typing_actions_for_message(message)
            events.append(
                Event(
                    now,
                    message,
                    clear=False,
                    speed=CHAT_CHARS_PER_SECOND,
                    prefix=prefix,
                    actions=actions,
                )
            )
            now += len(actions) / CHAT_CHARS_PER_SECOND + max(float(pause), CHAT_READ_PAUSE)
            continue

        events.append(Event(now, line, clear=False, speed=BAUD_CHARS_PER_SECOND))
        now += len(line) / BAUD_CHARS_PER_SECOND + read_pause_for_line(line, float(pause))
    return events


EVENTS = build_events()


def rgba(color: tuple[int, int, int], alpha: int) -> tuple[int, int, int, int]:
    return color[0], color[1], color[2], alpha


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
        if event.actions:
            if chars < len(event.actions):
                current = event.prefix + apply_actions(event.actions[:chars])
                break
            lines.append(event.prefix + event.text)
            current = ""
            continue

        if chars < len(event.text):
            current = event.text[:chars]
            break

        lines.append(event.text)
        current = ""

    return lines[-ROWS:], current


def draw_terminal(img: Image.Image, t: float) -> None:
    draw = ImageDraw.Draw(img, "RGBA")
    lines, current = visible_screen(t)

    y = TOP
    for line in lines:
        draw.text((LEFT, y), line[:COLS], font=FONT, fill=rgba(AMBER, 238))
        y += LINE_H

    cursor_x = LEFT
    cursor_y = min(y + 3, TOP + (ROWS - 1) * LINE_H + 3)
    if current:
        draw.text((LEFT, y), current[:COLS], font=FONT, fill=rgba(AMBER_HOT, 245))
        cursor_x = LEFT + min(len(current), COLS) * CHAR_W
        cursor_y = y + 3

    if int(t * 2.0) % 2 == 0:
        draw.rectangle((cursor_x, cursor_y, cursor_x + 13, cursor_y + 19), fill=rgba(CURSOR, 220))


def render_frame(frame: int) -> Image.Image:
    absolute_t = frame / FPS
    img = Image.new("RGBA", (WIDTH, HEIGHT), (*BG, 255))
    if absolute_t < INTRO_BLACK:
        return img.convert("RGB")

    draw_terminal(img, absolute_t - INTRO_BLACK)
    return img.convert("RGB")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("frame_*.png"):
        old.unlink()

    for frame in range(FRAME_COUNT):
        render_frame(frame).save(OUT_DIR / f"frame_{frame:05d}.png", optimize=False)
        if frame % FPS == 0:
            print(f"rendered {frame // FPS:03d}s / {DURATION}s")
    print(f"frames: {OUT_DIR}")


if __name__ == "__main__":
    main()
