#!/usr/bin/env python3
"""Render a 1986 LBL / Cuckoo's Egg terminal reconstruction."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1280
HEIGHT = 720
FPS = 24
DURATION = 900.0
FRAME_COUNT = int(FPS * DURATION)
OUT_DIR = Path("/tmp/cuckoos_egg_1986_frames")

BG = (0, 0, 0)
GREEN = (88, 205, 112)
DIM = (46, 126, 62)
HOT = (154, 240, 162)
AMBER = (226, 177, 76)
BLUE = (116, 168, 218)
WHITE = (180, 218, 186)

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
LEFT = 44
TOP = 38
CHAR_H = max(25, FONT.getbbox("M")[3] - FONT.getbbox("M")[1] + 10)
COLS = 88
ROWS = 25
TYPED_SPEED = 9.0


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

    def clear(pause: float = 0.9) -> None:
        nonlocal t
        events.append(Event(t, "\f", "clear"))
        t += pause

    def wait(seconds: float) -> None:
        nonlocal t
        t += seconds

    def goto(seconds: float) -> None:
        nonlocal t
        t = max(t, seconds)

    # 00:00 - Admin accounting discrepancy.
    instant("LAWRENCE BERKELEY LABORATORY  UNIX ACCOUNTING CONSOLE", 1.6)
    instant("LBL COMPUTER SYSTEMS GROUP  -  AUGUST 1986", 1.4)
    instant("", 0.7)
    add("% cd /usr/local/acct", 0.8)
    add("% sa -m /usr/adm/acct", 1.0)
    instant("login accounting summary by user", 0.55)
    add("% ac -p", 1.0)
    instant("reading /usr/adm/wtmp", 0.55)
    instant("reading /usr/adm/acct", 0.55)
    instant("billing table: /usr/local/acct/billtab", 0.55)
    instant("", 0.35)
    instant("connect-time total:       0000147.38 hours", 0.45)
    instant("billable total:           0000147.23 hours", 0.45)
    instant("difference:                    $0.75", 1.1)
    instant("", 0.5)
    instant("unbilled login: HUNTER  ttyd23  00:00:09", 0.85)
    instant("billing address: NONE", 1.7)
    add("% grep -i '^hunter:' /etc/passwd", 0.8)
    instant("hunter:V4q4Wc8s6dZpE:32765:31:Hunter:/usr/guest/hunter:/bin/sh", 1.6)
    add("% last hunter", 0.9)
    instant("hunter   ttyd23       Aug 1986 03:42 - 03:42  (00:00)", 0.7)
    instant("hunter   ttyd23       Aug 1986 23:18 - 23:21  (00:03)", 1.5)
    add("% lastcomm hunter", 1.0)
    instant("sh          hunter   ttyd23     0.02 secs 03:42", 0.55)
    instant("date        hunter   ttyd23     0.01 secs 03:42", 1.5)
    add("% mail", 0.7)
    instant("From National Computer Security Center", 0.55)
    instant("Subject: MILNET login attempts from LBL", 0.55)
    instant("Someone from the laboratory attempted entry through MILNET.", 1.8)
    add("% who", 0.8)
    instant("cliff    tty03   Aug 1986 09:18", 0.5)
    instant("sysmgr   tty07   Aug 1986 09:02", 0.5)
    instant("operator console Aug 1986 08:00", 1.8)
    wait(16.0)

    # 01:45 - Attacker dials through packet network.
    clear()
    instant("REMOTE TERMINAL SESSION  -  1200 BAUD MODEM", 1.3)
    instant("CAPTURE BUFFER: OFF", 1.1)
    instant("", 0.8)
    add("ATZ", 0.7, speed=8)
    instant("OK", 0.7)
    add("ATE0 V1 X4 S7=60", 0.8, speed=8)
    instant("OK", 0.8)
    add("ATDT0,0130,1200", 1.2, speed=7)
    instant("CONNECT 1200", 2.5)
    instant("please type your terminal identifier", 0.7)
    add("A", 0.8, speed=5)
    instant("-3124-044-", 0.7)
    instant("please log in:", 0.35)
    append(" LBLGATE;X25", 1.1, speed=7)
    instant("password:", 0.9)
    instant("HOST CALL CONNECTED", 0.9)
    instant("", 0.35)
    instant("4.2 BSD UNIX  (lbl-gw)", 0.9)
    instant("login: ", 0.2)
    append("guest", 0.6, speed=7)
    instant("Password:", 0.8)
    instant("Login incorrect", 0.7)
    instant("login: ", 0.2)
    append("field", 0.6, speed=7)
    instant("Password:", 0.8)
    instant("Login incorrect", 0.7)
    instant("login: ", 0.2)
    append("hunter", 0.65, speed=7)
    instant("Password:", 1.1)
    instant("Last login: previous night on ttyd23", 0.7)
    instant("Berkeley UNIX 4.2BSD  LBL gateway", 1.3)
    instant("% ", 0.15)
    append("stty erase ^H", 0.7, speed=7)
    instant("% ", 0.15)
    append("who", 0.7, speed=7)
    instant("cliff    tty03   Aug 1986 09:18", 0.35)
    instant("sysmgr   tty07   Aug 1986 09:02", 0.35)
    instant("hunter   ttyd23  Aug 1986 12:11", 0.75)
    instant("% ", 0.15)
    append("finger", 0.7, speed=7)
    instant("Login     Name              TTY Idle  When", 0.35)
    instant("cliff     Clifford Stoll    03        Aug 1986 09:18", 0.35)
    instant("sysmgr    System Staff       07   25   Aug 1986 09:02", 0.35)
    instant("hunter    Hunter            23        Aug 1986 12:11", 1.2)
    instant("% ", 0.15)
    append("cat /etc/passwd", 0.8, speed=7)
    instant("root:NNc3A4nJ5b9mQ:0:0:System Manager:/:/bin/csh", 0.35)
    instant("daemon:*:1:1:Owner of many system processes:/:", 0.35)
    instant("guest::31:31:Guest:/usr/guest:/bin/sh", 0.35)
    instant("field:K72xYbP3vP8lA:43:31:Field Service:/usr/guest/field:/bin/sh", 0.35)
    instant("hunter:V4q4Wc8s6dZpE:32765:31:Hunter:/usr/guest/hunter:/bin/sh", 1.2)
    instant("% ", 0.15)
    append("su", 0.55, speed=7)
    instant("Password:", 0.9)
    instant("Sorry", 1.3)
    wait(20.0)

    # 03:50 - Admin line monitoring.
    clear()
    instant("LBL SYSTEMS ROOM  -  OFF-LINE LINE MONITORS", 1.4)
    instant("RS232 PATCH PANEL: incoming X.25 lines", 1.1)
    instant("", 0.7)
    add("% ls -l /dev/ttyd23 /dev/ttyd24 /dev/ttyd25", 0.8)
    instant("crw-rw-rw-  1 root  wheel  12, 23 Aug 1986 /dev/ttyd23", 0.45)
    instant("crw-rw-rw-  1 root  wheel  12, 24 Aug 1986 /dev/ttyd24", 0.45)
    instant("crw-rw-rw-  1 root  wheel  12, 25 Aug 1986 /dev/ttyd25", 1.1)
    instant("PATCH: X25 PORT 13 -> PRINTER 04 -> FLOPPY LOGGER", 0.65)
    instant("OFF-LINE RS232 MONITOR: BIDIRECTIONAL COPY", 0.55)
    instant("PRINTER 04: READY", 0.55)
    instant("FLOPPY CAPTURE: /usr/adm/x25.cap", 0.55)
    instant("ALARM STRING: hunter field root guest", 1.1)
    add("% tail -f /usr/adm/x25.cap", 0.9)
    instant("12:15:08 ttyd23 << who", 0.45)
    instant("12:15:10 ttyd23 << finger", 0.45)
    instant("12:15:14 ttyd23 << cat /etc/passwd", 0.45)
    instant("12:15:21 ttyd23 << su", 0.45)
    instant("12:15:28 ttyd23 >> Sorry", 1.0)
    instant("", 0.3)
    instant("ALARM: STOLEN ACCOUNT ACTIVE ON X25 PORT 13", 0.8)
    instant("PAGER DIALER: OPERATOR NOTIFIED", 1.2)
    add("% ps aux | grep hunter", 0.8)
    instant("hunter  212  0.1  1.2  140  64 ttyd23 S 12:11 0:00 -sh", 0.6)
    instant("root    247  0.0  0.4   48  24 tty03  S 12:16 0:00 grep hunter", 1.5)
    wait(18.0)

    # 04:45 - Emacs movemail incident.
    clear()
    instant("LIVE PRINTER COPY  -  ttyd23  -  DO NOT DISCONNECT", 1.1)
    instant("", 0.5)
    instant("% ls -l /usr/local/emacs/etc/movemail", 0.65)
    instant("-rwsr-xr-x  1 root  daemon  24576 Jul 17 1986 /usr/local/emacs/etc/movemail", 1.0)
    instant("% strings /usr/local/emacs/etc/movemail | grep -i spool", 0.7)
    instant("/usr/spool/mail/%s", 0.3)
    instant("movemail: lock failed", 0.3)
    instant("movemail: cannot move mailbox", 0.9)
    instant("% cd /tmp", 0.5)
    instant("% vi .m", 0.8)
    instant("\".m\" 5 lines, 164 characters", 1.2)
    instant("% chmod 755 .m", 0.7)
    instant("% /usr/local/emacs/etc/movemail .m /usr/lib/periodic/...", 1.2)
    instant("movemail: mailbox moved", 0.8)
    instant("% ls -l /usr/lib/periodic/...", 0.8)
    instant("-rwxr-xr-x  1 root  wheel  164  periodic system utility", 1.2)
    instant("printer note: prepared shell script renamed into system space", 1.1)
    instant("printer note: waiting for root-run periodic utility", 1.2)
    instant("% ", 0.15)
    append("whoami", 0.75, speed=7)
    instant("root", 0.9)
    instant("# ", 0.15)
    append("pwd", 0.65, speed=7)
    instant("/tmp", 0.65)
    instant("# ", 0.15)
    append("cp /etc/passwd /usr/guest/hunter/.p", 0.8, speed=7)
    instant("# ", 0.15)
    append("chmod 600 /usr/guest/hunter/.p", 1.0, speed=7)
    wait(16.0)

    clear()
    instant("LBL ADMIN CONSOLE  -  SAME SESSION", 1.0)
    instant("", 0.5)
    add("% lastcomm movemail hunter ttyd23", 0.7)
    instant("movemail  S  hunter   ttyd23   0.08 secs 12:21", 0.8)
    add("% lastcomm sh root", 0.7)
    instant("sh        S  root     __       0.03 secs 12:22", 0.9)
    add("% ls -l /usr/lib/crontab /usr/lib/crontab.local", 0.7)
    instant("-rw-r--r--  1 root  wheel  1480 May 16 1986 /usr/lib/crontab", 0.55)
    instant("-rw-r--r--  1 root  wheel   230 Aug 1986 /usr/lib/crontab.local", 0.8)
    add("% ls -l /usr/local/emacs/etc/movemail", 0.6)
    instant("-rwsr-xr-x  1 root  daemon  24576 Jul 17 1986 movemail", 0.7)
    add("% echo 'movemail setuid path confirmed' >> /usr/adm/intruder.log", 0.6)
    add("% echo 'keep line open - printer capture complete' >> /usr/adm/intruder.log", 1.0)
    instant("operator note: external monitor sees every keystroke", 1.0)
    instant("operator note: do not send mail about this; use telephone only", 1.5)
    wait(16.0)

    # 05:45 - Pivoting.
    clear()
    instant("ttyd23  ROOT SHELL  -  ARPANET/MILNET PIVOT", 1.0)
    instant("# ", 0.15)
    append("telnet milnet-gw", 0.9, speed=7)
    instant("Trying milnet-gw ...", 0.45)
    instant("Connected to milnet-gw.", 0.45)
    instant("Escape character is '^]'.", 0.45)
    instant("", 0.3)
    instant("MILNET GATEWAY  UNIX 4.2", 0.55)
    instant("login: ", 0.2)
    append("guest", 0.55, speed=7)
    instant("Password:", 0.75)
    instant("Login incorrect", 0.45)
    instant("login: ", 0.2)
    append("field", 0.55, speed=7)
    instant("Password:", 0.75)
    instant("Login incorrect", 0.45)
    instant("login: ", 0.2)
    append("system", 0.55, speed=7)
    instant("Password:", 0.75)
    instant("Login incorrect", 0.7)
    instant("Connection closed by foreign host.", 0.8)
    instant("# ", 0.15)
    append("finger @milnet-gw", 0.75, speed=7)
    instant("[milnet-gw]", 0.3)
    instant("Login     Name              TTY Idle  When", 0.3)
    instant("root      System Manager    co        Aug 1986 07:12", 0.3)
    instant("ops       Operations        01   2d   Aug 1986 19:04", 0.7)
    instant("# ", 0.15)
    append("telnet army-host", 0.8, speed=7)
    instant("Trying army-host ...", 0.4)
    instant("Connected to army-host.", 0.45)
    instant("login: ", 0.2)
    append("guest", 0.55, speed=7)
    instant("Password:", 0.7)
    instant("Last login: previous week on tty05", 0.5)
    instant("% ", 0.15)
    append("who", 0.5, speed=7)
    instant("guest    tty05   Aug 1986 12:39", 0.3)
    instant("ops      console Aug 1986 07:12", 0.4)
    instant("% ", 0.15)
    append("find /usr/guest /usr/spool/mail -exec grep -i sdi {} \\;", 1.0, speed=7)
    instant("mail/ops: meeting notes mention SDI budget review", 0.35)
    instant("guest/doc: no sensitive material on this system", 0.6)
    instant("% ", 0.15)
    append("logout", 0.6, speed=7)
    instant("Connection closed by foreign host.", 0.9)
    wait(20.0)

    # 06:55 - Traceback admin.
    clear()
    instant("LBL TRACEBACK COORDINATION  -  LIVE INTRUSION", 1.1)
    instant("", 0.5)
    instant("12:41:16  ALARM: ttyd23 account HUNTER", 0.45)
    instant("12:41:18  LBL operator called in", 0.45)
    instant("12:41:23  TYMNET network control notified", 0.45)
    instant("12:42:03  inbound path: OAKLAND PAD", 0.45)
    instant("12:43:11  trace continues through X.25 gateway", 0.45)
    instant("12:46:37  modem pool: defense contractor, McLean VA", 0.45)
    instant("12:48:02  long-distance records requested", 0.45)
    instant("12:52:18  international packet link suspected", 1.2)
    add("% grep ttyd23 /usr/adm/x25.cap | tail", 0.7)
    instant("12:39:54 ttyd23 << telnet milnet-gw", 0.35)
    instant("12:40:28 ttyd23 << finger @milnet-gw", 0.35)
    instant("12:41:02 ttyd23 << telnet army-host", 0.35)
    instant("12:42:17 ttyd23 << find ... grep -i sdi", 0.8)
    add("% echo 'telephone trace needs longer connect time' >> /usr/adm/trace.log", 1.0)
    instant("network note: sessions too brief for final local-loop trace", 1.2)
    instant("plan: create protected SDI files on obscure LBL host", 1.6)
    wait(18.0)

    # 07:45 - Admin creates bait and attacker searches it.
    clear()
    instant("LBL INTERNAL HOST  -  SDINET STINGER FILES", 1.0)
    instant("", 0.5)
    add("# mkdir /usr/guest/sdinet", 0.6)
    add("# chown sdiuser /usr/guest/sdinet", 0.6)
    add("# chmod 700 /usr/guest/sdinet", 0.6)
    add("# vi /usr/guest/sdinet/README", 0.8)
    instant("\"README\" 14 lines, 912 characters", 0.7)
    add("# vi /usr/guest/sdinet/SDINET", 0.8)
    instant("\"SDINET\" 2260 lines, 118944 characters", 0.7)
    add("# vi /usr/guest/sdinet/REQUESTS", 0.8)
    instant("\"REQUESTS\" 23 lines, 1240 characters", 0.7)
    instant("FILE TIMESTAMP WATCH: /usr/guest/sdinet", 0.5)
    instant("PAGER WATCH: ttyd23 and SDINET access", 0.5)
    instant("PAGER DIALER READY", 1.0)
    wait(14.0)

    clear()
    instant("ttyd23  ROOT SHELL  -  FILE SEARCH", 0.9)
    instant("# ", 0.15)
    append("find / -name '*sdi*' -print", 0.9, speed=7)
    instant("/usr/guest/sdinet", 0.35)
    instant("/usr/guest/sdinet/SDINET", 0.35)
    instant("/usr/guest/sdinet/REQUESTS", 0.9)
    instant("# ", 0.15)
    append("cd /usr/guest/sdinet", 0.6, speed=7)
    instant("# ", 0.15)
    append("ls -l", 0.55, speed=7)
    instant("-rw-------  1 sdiuser  staff    912 Jan 16 1987 README", 0.3)
    instant("-rw-------  1 sdiuser  staff 118944 Jan 16 1987 SDINET", 0.3)
    instant("-rw-------  1 sdiuser  staff   1240 Jan 16 1987 REQUESTS", 0.7)
    instant("# ", 0.15)
    append("more SDINET", 0.8, speed=7)
    instant("Strategic Defense Initiative network support notes", 1.0)
    instant("Contract routing matrix: laboratory liaison offices", 1.0)
    instant("Data requests must reference project mailbox SDINET", 1.0)
    instant("--More--", 2.0)
    instant("Distribution: laboratory liaison office", 1.0)
    instant("Additional supporting material available by postal request.", 1.0)
    instant("--More--", 2.0)
    wait(39.0)

    # 08:50 - Long trace first attempt.
    clear()
    instant("LBL MONITOR  -  SDINET OPENED  -  JANUARY 16 1987", 1.0)
    instant("", 0.4)
    instant("14:18:03  FILE ALARM: /usr/guest/sdinet/SDINET", 0.45)
    instant("14:18:04  ttyd23 still connected", 0.45)
    instant("14:18:10  TYMNET NOC trace active", 0.45)
    instant("14:20:00  elapsed: 00:01:57", 0.45)
    instant("14:30:00  elapsed: 00:11:57", 0.45)
    instant("14:45:00  elapsed: 00:26:57", 0.45)
    instant("15:05:00  elapsed: 00:46:57", 0.45)
    instant("15:19:44  elapsed: 01:01:41", 0.8)
    instant("", 0.3)
    instant("TRACE UPDATE: international X.25 path held", 0.55)
    instant("TRACE UPDATE: West Germany gateway", 0.55)
    instant("BUNDESPOST TRACE: University of Bremen path", 0.55)
    instant("BUNDESPOST TRACE: Hannover public telephone", 0.55)
    instant("TRACE STATUS: source narrowed, not yet enough evidence", 1.4)
    add("% echo 'SDINET first trace reached Hannover public phone' >> /usr/adm/trace.log", 0.9)
    wait(26.0)

    # 10:00 - Wider method and target pattern.
    goto(600.0)
    clear()
    instant("LBL LOGBOOK  -  PASSWORD FILES AND TARGETS", 1.0)
    instant("", 0.5)
    add("% grep ttyd23 /usr/adm/x25.cap | grep passwd", 0.7)
    instant("ttyd23 << cat /etc/passwd", 0.35)
    instant("ttyd23 << ftp remote-host", 0.35)
    instant("ttyd23 << get /etc/passwd passwd.remote", 0.9)
    add("% grep ttyd23 /usr/adm/x25.cap | grep -i nuclear", 0.7)
    instant("ttyd23 << find / -exec grep -i nuclear {} \\;", 0.45)
    add("% grep ttyd23 /usr/adm/x25.cap | grep -i kh-11", 0.7)
    instant("ttyd23 << grep -i kh-11 notes/*", 0.45)
    add("% grep ttyd23 /usr/adm/x25.cap | grep -i norad", 0.7)
    instant("ttyd23 << grep -i norad mail/*", 0.9)
    instant("operator note: encrypted password files copied offsite", 0.9)
    instant("operator note: later logins used English words and names", 0.9)
    instant("COUNT: about 450 computers attacked; more than 30 entered", 1.4)
    wait(28.0)

    # 11:00 - German trace correlation.
    goto(660.0)
    clear()
    instant("TRACE CORRELATION  -  LATE 1986 / EARLY 1987", 1.0)
    instant("", 0.5)
    instant("TYMNET TRACE: full X.25 calling addresses received", 0.55)
    instant("TRACE UPDATE: Oakland dial-up Tymnet port was only first hop", 0.55)
    instant("TRACE UPDATE: McLean defense-contractor modem pool closed", 0.55)
    instant("TRACE UPDATE: new paths arrive through West Germany", 0.55)
    instant("BUNDESPOST TRACE: University of Bremen", 0.55)
    instant("BUNDESPOST TRACE: University of Karlsruhe", 0.55)
    instant("BUNDESPOST TRACE: public dial-up modem in another German city", 1.0)
    add("% echo 'keep SDINET large enough for one-hour trace' >> /usr/adm/trace.log", 0.8)
    instant("network note: local-loop trace still needs long connection", 1.0)
    instant("network note: Bundespost technicians standing by", 1.2)
    wait(34.0)

    # 12:00 - Final SDINET trace.
    goto(720.0)
    clear()
    instant("BUNDESPOST TRACE  -  SDINET THIRD ATTEMPT  -  JUNE 23 1987", 1.0)
    instant("", 0.5)
    instant("18:02 MEZ  Bremen path active", 0.45)
    instant("18:05 MEZ  Datex-P / X.25 path held", 0.45)
    instant("18:18 MEZ  SDINET transfer still running", 0.45)
    instant("18:31 MEZ  local-loop trace assigned", 0.45)
    instant("18:43 MEZ  fixed line identified in Hannover", 0.45)
    instant("18:45 MEZ  subscriber information request complete", 0.45)
    instant("", 0.3)
    instant("TRACE RESULT: MARKUS HESS  alias URMEL", 0.9)
    instant("TRACE RESULT: line assigned to Hess's access path", 1.1)
    add("% echo 'third SDINET trace identified fixed line' >> /usr/adm/trace.log", 0.9)
    wait(42.0)

    # 13:10 - Search and prosecution timeline.
    goto(790.0)
    clear()
    instant("CASE SUMMARY  -  GERMAN INVESTIGATION", 1.0)
    instant("", 0.5)
    instant("JUNE 27 1987: police searched Hess residence and workplace", 1.0)
    instant("EVIDENCE: magnetic tapes and hundreds of diskettes seized", 1.0)
    instant("HANDLE LIST: Urmel, Pengo, Pedro, DOB, Hagbard Celine", 1.0)
    instant("KGB CONTACT: East Berlin intermediary named Sergej in German accounts", 1.0)
    instant("", 0.4)
    instant("MARCH 1989: wider KGB-hack arrests before the espionage trial", 1.0)
    instant("FEBRUARY 15 1990: Hess, Peter Carl, Dirk Brzezinski convicted", 1.0)
    instant("SENTENCES: suspended terms reported from 14 months to two years", 1.0)
    instant("", 0.4)
    instant("LBL NOTE: research laboratory, no classified computing in this case", 1.0)
    instant("SDINET NOTE: fictitious government-styled bait text", 1.4)
    wait(22.0)

    # 14:20 - Closing.
    goto(860.0)
    clear()
    instant("TRACE COMPLETE", 2.0)
    instant("", 0.6)
    instant("CASE: LAWRENCE BERKELEY LABORATORY INTRUSION", 1.2)
    instant("PERIOD: AUGUST 1986 - JUNE 1987", 1.2)
    instant("CASE OUTCOME: SEARCHES IN 1987, CONVICTIONS REPORTED FEBRUARY 15 1990", 1.2)
    instant("PATH: DIAL-UP MODEM -> X.25/TYMNET -> LBL UNIX", 1.2)
    instant("TRACE PATH: OAKLAND -> MCLEAN -> BREMEN / KARLSRUHE -> HANNOVER", 1.2)
    instant("EVIDENCE: ACCOUNTING RECORDS, PRINTER CAPTURES, LINE TRACES", 1.2)
    instant("OBSERVED METHODS: DEFAULT ACCOUNTS, PASSWORD FILES, GNU EMACS MOVEMAIL", 1.2)
    instant("STINGER: PROTECTED SDI FILES HELD THE CONNECTION OPEN", 2.0)
    instant("", 0.8)
    instant("LBL SYSTEMS GROUP", 1.2)
    instant("END OF TRACE LOG", 1.0)
    wait(max(0.0, 899.0 - t))

    return events


def text_at(ev: Event, now: float) -> str:
    if ev.mode not in {"typed", "append_typed"}:
        return ev.text
    chars = int(max(0.0, now - ev.start) * ev.speed)
    return ev.text[: min(len(ev.text), chars)]


def line_color(line: str) -> tuple[int, int, int]:
    stripped = line.strip()
    if not stripped:
        return GREEN
    admin_prefixes = (
        "LAWRENCE",
        "LBL ",
        "RS232",
        "PATCH:",
        "OFF-LINE",
        "PRINTER",
        "FLOPPY",
        "FILE ",
        "ALARM",
        "PAGER",
        "TRACE",
        "BUNDESPOST",
        "COUNT:",
        "JUNE",
        "MARCH",
        "FEBRUARY",
        "HANDLE",
        "KGB",
        "SENTENCES",
        "TYMNET",
        "network note",
        "operator note",
        "plan:",
        "CASE:",
        "CASE OUTCOME:",
        "LBL NOTE:",
        "SDINET NOTE:",
        "PERIOD:",
        "PATH:",
        "EVIDENCE:",
        "OBSERVED",
        "STINGER:",
        "END",
    )
    if stripped.startswith(admin_prefixes):
        return AMBER
    if stripped.startswith(("REMOTE", "ttyd23", "LIVE PRINTER", "4.2 BSD", "MILNET")):
        return BLUE
    if stripped.startswith(("%", "#", "AT", "login:", "please", "-", "CONNECT", "password:", "Password:")):
        return HOT
    if "incorrect" in stripped or "Sorry" in stripped:
        return WHITE
    return GREEN


def wrap_line(line: str) -> list[str]:
    if len(line) <= COLS:
        return [line]
    chunks = []
    current = line
    while len(current) > COLS:
        cut = current.rfind(" ", 0, COLS)
        if cut < 20:
            cut = COLS
        chunks.append(current[:cut])
        current = "  " + current[cut:].lstrip()
    chunks.append(current)
    return chunks


def render_state(events: list[Event], now: float) -> list[str]:
    lines: list[str] = []
    for ev in events:
        if ev.start > now:
            break
        if ev.mode == "clear":
            lines = []
            continue
        rendered = text_at(ev, now)
        if ev.mode in {"append_typed", "append_instant"} and lines:
            lines[-1] += rendered
        else:
            for part in rendered.splitlines() or [""]:
                lines.append(part)
        expanded: list[str] = []
        for line in lines:
            expanded.extend(wrap_line(line))
        lines = expanded[-ROWS:]
    return lines


def render_frame(events: list[Event], frame_idx: int, out_dir: Path) -> None:
    now = frame_idx / FPS
    lines = render_state(events, now)
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)

    # Very subtle terminal border only, no CRT scanlines.
    draw.rectangle((0, 0, WIDTH - 1, HEIGHT - 1), outline=(3, 11, 5))

    y = TOP
    for line in lines:
        color = line_color(line)
        draw.text((LEFT, y), line, font=FONT, fill=color)
        y += CHAR_H

    # Cursor.
    if lines:
        last = lines[-1]
        cursor_x = LEFT + min(len(last), COLS) * FONT.getlength("M")
        cursor_y = TOP + (len(lines) - 1) * CHAR_H + 3
        if int(now * 2.0) % 2 == 0:
            draw.rectangle((cursor_x, cursor_y, cursor_x + 10, cursor_y + 19), fill=GREEN)

    out_path = out_dir / f"frame_{frame_idx:05d}.png"
    image.save(out_path)


def render(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    events = build_events()
    for frame_idx in range(FRAME_COUNT):
        render_frame(events, frame_idx, out_dir)
        if frame_idx and frame_idx % (FPS * 30) == 0:
            print(f"rendered {frame_idx // FPS:03d}s / {int(DURATION)}s", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", type=Path, default=OUT_DIR)
    args = parser.parse_args()
    render(args.out_dir)


if __name__ == "__main__":
    main()
