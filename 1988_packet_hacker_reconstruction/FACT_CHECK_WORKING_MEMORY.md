# 1988 Reconstruction Fact-Check Working Memory

This file is the persistent working memory for the 1988 hacker-culture reconstruction. Keep detailed findings here so chat context can be compacted without losing the audit.

## User Direction

- Style is good.
- The goal is not parody now; it should be a historically accurate technical demonstration suitable for documentary-style use.
- Important correction from user: home DOS hackers often dialed into a service, shell, BBS, or packet network, then used `telnet` from there. They generally did not run DOS `telnet` directly from a home modem unless they had a real TCP/IP link such as campus Ethernet, packet driver, SLIP, or similar setup.
- Keep the 1988 video and 1983 video safe. Do not delete old versions.

## Current Rendered Video

- Project folder: `1988_packet_hacker_reconstruction`
- Current MP4: `1988_packet_hacker_reconstruction.mp4`
- Local copies may exist outside the repository and are not tracked.
- Duration: 330 seconds / 5:30.
- Current video has a direct DOS `NCSA TELNET` scene near the end. This is the biggest realism concern.

## Strong Findings So Far

### Direct DOS Telnet Needs Context Or Removal

The Unix-shell `telnet`, `ftp`, `finger`, and `whois` scenes are good because they happen after the caller dials into a shell.

The direct DOS `C:\NCSA>TELNET 192.0.2.44` scene is only realistic if the PC is on a TCP/IP network with Ethernet/packet driver, SLIP, or equivalent. For a home modem hacker workflow, it should be removed or reframed as a campus/network-lab PC scene. Since the user wants dial-up hacker culture, best correction is to remove this DOS telnet scene and spend that time on dial-up to a shell/PAD, then telnet from the remote Unix account.

### Telenet Local Dial-Up Should Be 1200 7E1

The script currently starts Telix in `COM1 2400 8N1`, then dials local Telenet and displays `CONNECT 1200`. Period references often describe Telenet access as 1200 baud, 7 data bits, even parity, 1 stop bit.

Correction: before dialing Telenet, use `COM1 1200 7E1` or show `Alt-P`/setup equivalent. Keep 2400 8N1 for BBS and campus shell lines where plausible.

### PC Pursuit/Telenet Workflow Is The Right Core

The current `@` prompt and `C DIAL408/12,PCP0442` style workflow is in the right family for PC Pursuit/Telenet outdial access. Need verify exact prompts/password order, but the concept is period-correct.

### Later Tools Must Stay Out

Do not add ToneLoc, THC-Scan, SATAN, Nmap, Crack, John the Ripper, L0phtCrack, or 1990s scanner/password tools.

## Current Script Areas To Audit

- DOS startup and `MODE COM1:2400,N,8,1`.
- `BASICA` banner/version for PC DOS 3.30.
- Telix 3.10 date/version and whether the shown banner should be toned down.
- Hayes command `ATE0 V1 X4 S7=60 S11=55`.
- Telenet banner, `TERMINAL=`, `@`, `FULL`, `STAT`, `MAIL`, `D`, `C DIAL408/12,PCP0442`.
- BBS file area names and Phrack issue 22 timing.
- XMODEM block output style.
- 4.3BSD login, `who`, `finger`, `whois`, `telnet`, `ftp`, `cat`.
- VAX/VMS V5.0 login and DCL commands.
- Sendmail 5.59 reference.
- NCSA Telnet / `CONFIG.TEL` scene.

## Patch Bias If User Wants A Corrected Cut

Keep the current good video. Make a corrected copy/version:

- `1988_packet_hacker_reconstruction_v2_factchecked.mp4`

Likely visual script changes:

- Set Telenet dialing scene to `1200 7E1`.
- Remove direct DOS `NCSA TELNET` scene or explicitly label it as a campus Ethernet PC. Since no in-video explanatory text is desired, removal is cleaner.
- Replace removed scene with more remote-shell use: from dial-up Unix shell, run `telnet`, `ftp`, `finger`, `whois`; optionally use `rlogin`/`rsh` only descriptively and avoid exploit payloads.
- Consider adding `tip`/`cu` only if verified and if it fits the exact host shown.
- Keep targets fictional: 555 numbers, 192.0.2.0/24, 198.51.100.0/24.

## Source Links Already In Project Notes

See `reference_1988_packet_hacker_reconstruction.md` for the source list. Add deeper source notes below as they are checked.

## Detailed Audit Notes

### 1. Local DOS Telnet / NCSA Telnet

Verdict: historically real, but context-sensitive.

Evidence:

- NCSA Telnet existed for MS-DOS and could connect directly from a PC to Internet hosts, but it required the PC to already be on a TCP/IP network. A contemporary Internet guide says NCSA Telnet ran on MS-DOS machines with network connections and lists an Ethernet adapter/cable and an Internet address as requirements: https://www.rigacci.org/docs/biblio/online/iguru/tig08.htm
- That same guide shows NCSA startup syntax such as `c:\ telnet hostname`, but frames it as a networked IBM PC tool, not an ordinary terminal program over a Hayes modem.
- RFC 1055, June 1988, confirms SLIP existed and was used for point-to-point serial TCP/IP links, sometimes dial-up, at 1200 bps through 19.2 kbps: https://datatracker.ietf.org/doc/html/rfc1055

Implication for video:

- Direct `C:\NCSA>TELNET 192.0.2.44` is not impossible in 1988, but it reads like a campus Ethernet or specialized SLIP setup.
- The user is correct that the more typical hacker-culture flow is: dial into a BBS, PAD, Unix shell, college account, or commercial service first; then run `telnet`, `ftp`, `finger`, and `whois` from there.
- Recommended patch: remove the NCSA/DOS telnet scene from the main cut, or turn it into an explicitly separate campus Ethernet scene. Removal is cleaner.

### 2. Telenet / PAD / PC Pursuit

Verdict: strong fit, but port settings should be corrected.

Evidence:

- Phrack issue 22, file 4, December 1988, describes Telenet as a central starting point, including dial-up access, the `TERMINAL=` prompt, the `@` PAD prompt, `C` connect command, NUA scanning, outdials, and disconnect/continue behavior: https://phrack.org/issues/22/4
- The same Phrack file gives the local dial-up lookup number as `1200 7E1` and shows the `TERMINAL=` prompt and `@` prompt workflow.
- Atari Explorer Jan/Feb 1988 PC Pursuit article says to call Telenet access at 7 bits, even parity, 1 stop bit, then use `MAIL`, username `Phones`, password `Phones` for access-number lookup: https://www.atarimania.com/mags/pdf/Atari_Explorer_January_February_1988.pdf
- A 1987 Unix `dialinfo` script for PC Pursuit shows the `C DIAL408/12,<Telenet ID>` workflow, password prompt, then remote outdial modem commands: https://mirrors.nycbug.org/pub/The_Unix_Archive/Unix_Usenet/comp.sources.unix/1987-March/001637.html

Current video:

- Good: `TERMINAL=`, `@`, `MAIL`, `PHONES`, `C DIAL408/12,PCP0442`, `PASSWORD =`, remote Hayes outdial, `ATDT`.
- Needs correction: Telix starts `COM1 2400 8N1` before local Telenet. Make this `COM1 1200 7E1` for Telenet, then switch to 2400 8N1 for ordinary BBS/shell calls.

### 3. Wardialing / Carrier Scanning

Verdict: good if kept homemade and slow.

Evidence:

- Phrack issue 22 describes phone-prefix carrier scanning as a known method and says software existed for many computers by 1988: https://phrack.org/issues/22/4
- Named packaged DOS wardialers commonly remembered today, such as ToneLoc and THC-Scan, are later and should not appear.

Current video:

- Good: homemade `BASICA WARDSCR.BAS`, sparse carrier list, no ToneLoc/THC-Scan/Nmap.
- Minor realism note: showing exact `CARRIER 2400` is fine if the modem has extended result codes enabled.

### 4. Telix / Procomm / Script Files

Verdict: tools fit; one file-extension detail likely needs cleanup.

Evidence:

- Telix 3.10 fits late 1988; release-note references place Telix 3.10 at 10 October 1988.
- Procomm Plus was documented by a 1987 Datastorm user manual and includes PC Pursuit, dialing directories, scripts, and file-transfer concepts: https://books.google.com/books/about/Procomm_plus.html?id=5NBjngEACAAJ
- Telix SALT scripts used `.SLT` for source and `.SLC` for compiled scripts according to Telix manual text: https://www.scribd.com/document/839626903/TELIX and mirrored help text at https://discmaster.textfiles.com/file/6213/BlackBox.cdr/com_term/tlx315ng.arj/TELIX.NG/ng4cf7c.html

Current video:

- Good: `TELIX EXE`, `PROCOMM EXE`, `PCPLUS EXE` in a DOS communications directory.
- Likely wrong: `PCP ASP` beside Telix. `.ASP` is Procomm Plus/ASPECT script naming. Telix scripts were SALT scripts, usually source/compiled script files rather than `.ASP`.
- Recommended patch: either run `PCPLUS` for the PC Pursuit scripted section, or rename the file to a Telix-style script such as `PCP.SLT`/`PCP.SLC`.

### 5. Hayes / Modem Commands

Verdict: good.

Evidence:

- IBM’s Hayes Smartmodem 2400 quick-reference-derived command list includes `AT`, `D`, `E0/E1`, `V1`, `X4`, `S` registers, `Z`, and speaker/volume commands: https://www.ibm.com/docs/en/aix/7.3?topic=troubleshooting-commands

Current video:

- `ATZ` fits.
- `ATE0 V1 X4 S7=60 S11=55` fits a Hayes-compatible modem.
- `ATDT...`, `CONNECT`, `BUSY`, and `NO CARRIER` fit.

### 6. DOS / BASIC

Verdict: mostly good; exact BASIC banner not fully verified.

Evidence:

- PCjs documents IBM PC DOS 3.30 as announced/released April 2, 1987 and includes `MODE.COM`, `BASIC.COM`, and `BASICA.COM` on the distribution disks: https://www.pcjs.org/software/pcx86/sys/dos/ibm/3.30/

Current video:

- Good: `IBM Personal Computer DOS Version 3.30` in December 1988.
- Good: `DATE`, `TIME`, `DIR`, `TYPE`, `COPY`, `CD`, `MODE COM1:2400,N,8,1`.
- Good: `12-29-1988` is Thursday.
- Needs cautious verification: `IBM Personal Computer BASIC Version A3.30`. It is plausible, but exact startup banner should be checked against an emulator/manual if we want documentary-level exactness.

### 7. Phrack / BBS Text-File Culture

Verdict: good.

Evidence:

- Phrack issue 22 release date is 23 December 1988, six days before the video date: https://phrack.org/issues/22/1
- Issue 22 includes `A Novice's Guide To Hacking (1989 Edition)`, `An Indepth Guide In Hacking Unix`, and an Internet worm report: https://phrack.org/issues/22/1

Current video:

- Good: a BBS carrying `P22_01.TXT`, `P22_04.TXT`, `P22_05.TXT`, and `WORMREP.TXT` on 29 December 1988.
- Good: XMODEM download of a Phrack text file.

### 8. Unix Shell Tools

Verdict: good when shown from a dialed-in Unix shell.

Evidence:

- A telnet guide shows Unix `telnet` usage, including `telnet> open host`, direct `telnet host`, nonstandard port use, `Trying`, `Connected`, and `Escape character is '^]'`: https://www.rigacci.org/docs/biblio/online/iguru/tig08.htm
- 4.3BSD Reno `finger(1)` supports `user [@host]` and reports login name, terminal, idle time, login time, and `.plan`/`.project` data: https://man.freebsd.org/cgi/man.cgi?manpath=4.3BSD+Reno&query=finger&sektion=1
- `whois` is historically old enough; modern BSD manuals note it appeared in BSD and RFC 954 is from October 1985. Use only generic fictional output.

Current video:

- Good: after `ATDT5550196` and a 4.3BSD shell login, use `who`, `finger`, `whois`, `telnet`, `ftp`, and `cat`.
- Good: this matches the user’s point: dial into service/shell first, then use Internet tools there.
- Minor: if being very strict, avoid exact invented hostnames/registries that look too modern; current documentation IP ranges are safe.

### 9. VAX/VMS

Verdict: VMS commands fit; access path should be improved.

Evidence:

- DEC VMS 5.0 release notes are April 1988: https://vtda.org/docs/computing/DEC/VMS/AA-LB22A-TE_VMS_Version_5.0_Release_Notes_Apr1988.pdf
- Bitsavers has the VMS 5.0 documentation set dated April 1988: https://www.bitsavers.org/pdf/dec/vax/vms/5.0/
- OpenVMS user documentation confirms DCL `SHOW USERS`, `DIRECTORY`, `TYPE`, and `LOGOUT` usage: https://docs.vmssoftware.com/vsi-openvms-user-s-manual/
- Phrack issue 22 describes VMS identification by `Username:` and discusses common account/default lore, matching the era’s hacker text-file culture: https://phrack.org/issues/22/4

Current video:

- Good: `VAX/VMS Version V5.0`, `Username:`, `$` DCL prompt, `SET TERMINAL/DEVICE_TYPE=VT100`, `SHOW USERS`, `DIRECTORY`, `TYPE`, `LOGOUT`.
- Needs correction: entering VMS via `telnet 192.0.2.31` from a Unix shell implies TCP/IP on VMS. That was possible via add-on products, but DECnet/PAD/terminal-server/direct dial-in is more representative for 1988 VMS.
- Recommended patch: reach VMS through Telenet/PAD or a dial-in line instead of Unix `telnet`, unless the scene explicitly establishes a TCP/IP-equipped VMS host.

Additional command syntax check:
- `SET TERMINAL/DEVICE_TYPE=VT100` is valid DCL syntax. OpenVMS help documents `/DEVICE_TYPE=terminal-type` and lists `VT100`; VMS docs also show `SET TERMINAL/INQUIRE` as the automatic terminal-detection form. Keeping `/DEVICE_TYPE=VT100` is acceptable for a manual VT100 terminal-emulation setup.
- `SHOW USERS` is valid DCL and displays interactive/subprocess/batch users.
- `DIRECTORY [filespec]`, `TYPE filespec`, and `LOGOUT` are valid DCL commands. `LOGOUT` is specifically the correct way to end an interactive terminal session.
- The corrected VMS scene should be through the Telenet/PAD path, not from Unix `telnet`, because that better matches typical 1988 VMS dial-up/packet access.

### 10. Morris Worm / Sendmail / Fingerd / Weak Passwords

Verdict: descriptive references are good; avoid payloads.

Evidence:

- Spafford’s technical report is dated 18 November 1988 and analyzes the Internet worm: https://docs.lib.purdue.edu/cstech/702/
- Spafford identifies BSD-derived Unix flaws, sendmail debug behavior, finger daemon overflow, rsh/rexec-style trust paths, and password guessing. Use descriptions only.

Current video:

- Good: `WORMREP.TXT` and `security-notes.88` mention weak passwords, `.rhosts`, sendmail debug, and fingerd patching without showing working exploit code.
- Needs caution: `220 mail.example.test Sendmail 5.59 ready` exact version should be verified or made generic. Safer screen text: `220 mail.example.test Sendmail ready`.

## High-Priority Corrections For A V2 Cut

1. Remove or reframe the direct DOS `NCSA TELNET` scene.
2. Change local Telenet setup to `1200 7E1`.
3. Replace VMS-over-Unix-telnet with VMS via PAD/direct dial-in, or clearly make it a TCP/IP-equipped VMS host.
4. Change `PCP ASP` to a Telix-style script file or use Procomm Plus for `.ASP`.
5. Consider removing exact `Sendmail 5.59` version string.
6. Verify or soften the exact `BASICA` banner.
