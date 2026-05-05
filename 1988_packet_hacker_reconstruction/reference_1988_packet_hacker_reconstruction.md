# 1988 Packet-Network Hacker Reconstruction Notes

Purpose: build a historically grounded terminal-capture reconstruction for 1988 hacker culture. The on-screen targets are fictional, but the tools, prompts, workflow, and limits should match the period.

## Date Window

Chosen screen date: Thursday, 29 December 1988.

Reasons:

- After Telix 3.10, documented as released 10 October 1988.
- After the Morris worm incident of 2 November 1988.
- After Phrack issue 22, released 23 December 1988, including "A Novice's Guide To Hacking (1989 Edition)".
- After the December 1988 VMS/SPAN "Father Christmas" worm period, allowing a brief period-accurate security-notes reference without showing exploit code.

## Programs And Services That Fit

| Item | Fits 1988? | Use in video |
| --- | --- | --- |
| MS-DOS / PC DOS 3.30 | Yes | Local PC environment. |
| Hayes-compatible modem commands | Yes | ATZ, ATE0/V1/X modes, ATDT, CONNECT, NO CARRIER. |
| Procomm / Procomm Plus | Yes | Terminal program and script-driven auto-logon idea. Procomm Plus manual was published in 1987. |
| Telix 3.10 | Yes | DOS terminal program, dialing directory, scripts, file transfers. |
| PC Pursuit | Yes | Telenet flat-rate long-distance outdial service used by hobbyists/BBS callers. |
| Telenet/Sprintnet PAD | Yes | Dial-up packet network with `TERMINAL=` and `@` prompt, `C`, `D`, `CONT`, `FULL`, `MAIL` style commands. |
| Tymnet | Yes | Packet network alternative; can be referenced but not central. |
| NCSA Telnet | Yes | MS-DOS/Mac telnet client released in 1986, mainly campus Ethernet/TCP/IP, not normal home dial-up. |
| KA9Q NOS | Yes | TCP/IP package from late 1985, more amateur packet radio / educational network than mainstream BBS hacking. |
| Unix telnet/finger/ftp/whois | Yes | Realistic after reaching an Internet-connected shell. |
| VAX/VMS V5.0 | Yes | VMS 5.0 documentation/release belongs to 1988. |
| XMODEM/YMODEM/ZMODEM | Yes | File transfer protocols in BBS/terminal culture. |
| Phrack | Yes | Hacker/phreak text-file culture; issue 22 was December 1988. |

## Programs To Exclude

| Item | Why excluded |
| --- | --- |
| ToneLoc | 1990s, not 1988. |
| THC-Scan | 1990s, not 1988. |
| SATAN | 1995, not 1988. |
| Nmap | 1997, not 1988. |
| Crack | Public Unix password cracker starts around 1990/1991, not 1988. |
| John the Ripper | 1996, not 1988. |
| L0phtCrack | 1990s Windows NT era, not 1988. |

## Authentic 1988 Attack/Exploration Patterns

- Dialing local and long-distance modem numbers.
- Using a terminal package with dialing directories, macros, and capture logs.
- Using Telenet/PC Pursuit to reach remote city outdials.
- Reading BBS text files and exchanging lists of systems, prompts, and default-account lore.
- Manual account probing on fictional systems, especially `guest`, `demo`, `test`, and same-as-login guesses.
- Finger/who/whois to gather usernames and host context on Internet-connected Unix systems.
- Anonymous FTP for public files.
- VMS DCL commands after a low-privilege login: `SHOW USERS`, `DIRECTORY`, `TYPE`, `LOGOUT`.
- Discussion of Morris-worm-era methods at a descriptive level: sendmail debug, fingerd, rsh/rexec trust, weak passwords. Do not recreate exploit strings.

## Safety/Production Constraints

- No live phone numbers, real passwords, or real target systems.
- Use 555 phone numbers and documentation IP ranges like 192.0.2.0/24 and 198.51.100.0/24.
- Do not show working exploit payloads or exploit source.
- The video itself should not contain disclaimers, "fake", "parody", or fourth-wall text.
- Keep the terminal pace readable and sparse. Long waits are historically plausible.

## Key Sources

- Telenet overview and `@`/`c 301 555` style access: https://en.wikipedia.org/wiki/Telenet
- PC Pursuit article in Atari Explorer Jan/Feb 1988: https://www.atarimania.com/mags/pdf/Atari_Explorer_January_February_1988.pdf
- PC Pursuit dial script showing Telenet `C DIAL408/12,...` workflow: https://mirrors.nycbug.org/pub/The_Unix_Archive/Unix_Usenet/comp.sources.unix/1987-March/001637.html
- Phrack issue 22, released 23 December 1988: https://phrack.org/issues/22/1
- Phrack "A Novice's Guide To Hacking (1989 Edition)": https://phrack.org/issues/22/4
- Procomm Plus user manual, 1987: https://books.google.com/books/about/Procomm_plus.html?id=5NBjngEACAAJ
- Procomm script examples (`WAITFOR`, `TRANSMIT`, `PAUSE`): https://www.gutenberg.org/files/80/old/2025.04.17/80-h.htm
- Telix 3.10 release note reference: https://files.mpoli.fi/unpacked/software/misc/pj2/tlx315-2.zip/telix315.new
- Telix manual details on SALT/scripts: https://www.scribd.com/document/839626903/TELIX
- NCSA Telnet released in 1986 and ran on MS-DOS/Mac: https://en.wikipedia.org/wiki/NCSA_Telnet
- NCSA Telnet DOS/campus use, config.tel, and Ethernet requirement: https://www.rigacci.org/docs/biblio/online/iguru/tig08.htm
- KA9Q NOS began in late 1985 and moved to IBM PC/MS-DOS: https://www.ka9q.net/code/ka9qnos/
- 4.3BSD finger command behavior: https://man.freebsd.org/cgi/man.cgi?manpath=4.3BSD+Reno&query=finger&sektion=1
- BSD ftp command history: https://manpages.org/ftp
- Unix telnet command behavior/history: https://manpages.org/telnet
- TOPS-20 login command reference: https://www.bourguet.org/v2/pdp10/cmds/login
- VMS 5.0 documentation index, April 1988: https://www.bitsavers.org/pdf/dec/vax/vms/5.0/
- VMS user manual examples for `HELP`, `SHOW USERS`, `LOGOUT`: https://docs.vmssoftware.com/vsi-openvms-user-s-manual/
- VMS command overview (`HELP`, `DIR`, `LOGOUT`): https://www.willemer.de/informatik/vms.htm
- Spafford technical report on the 1988 Internet worm: https://docs.lib.purdue.edu/cstech/702/
- LLNL historical article on the Morris worm and 1988 Internet scale: https://st.llnl.gov/news/look-back/1988-morris-worm-internets-first-cyberattack
- VMS/DECnet Father Christmas worm context: https://en.wikipedia.org/wiki/Father_Christmas_%28computer_worm%29
