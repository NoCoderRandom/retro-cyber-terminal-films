# V2 Correction Plan

This is the planned correction list if making a stricter documentary-style cut of `1988_packet_hacker_reconstruction.mp4`.

Do not delete the current MP4. Render a new file:

- `1988_packet_hacker_reconstruction_v2_factchecked.mp4`

## Main Historical Corrections

1. **Remove direct home-DOS telnet**
   - Current: `C:\NCSA>TELNET 192.0.2.44`.
   - Problem: NCSA Telnet on DOS was real, but it required the PC to already have TCP/IP networking, usually Ethernet/packet-driver or a specialized SLIP setup.
   - Better: keep `telnet`, `ftp`, `finger`, and `whois` on the remote Unix shell after dialing in.

2. **Fix Telenet line settings**
   - Current: Telix starts as `COM1 2400 8N1` before dialing Telenet.
   - Better: set Telenet access as `COM1 1200 7E1`, matching period Telenet access references.
   - Later BBS/shell lines can switch back to `2400 8N1`.

3. **Reach VMS through PAD/direct dial-in**
   - Current: Unix shell runs `telnet 192.0.2.31`, then VMS appears.
   - Problem: VMS over TCP/IP existed via add-ons, but plain VAX/VMS 5.0 was more commonly reached through DECnet, PAD/terminal server, or dial-in terminal lines.
   - Better: from Telenet `@`, connect to a fictional VAX PAD address, or dial a VMS modem line directly.

4. **Fix Telix script file naming**
   - Current: `PCP ASP`.
   - Problem: `.ASP` points to Procomm Plus ASPECT scripts, not Telix SALT.
   - Better: use `PCP.SLC` for Telix compiled script, or switch that scene to `PCPLUS` if showing `.ASP`.

5. **Remove exact Sendmail version**
   - Current: `Sendmail 5.59`.
   - Better: `Sendmail ready` or `Sendmail 5.x ready`, unless a specific 1988 version is verified.

6. **Soften BASIC banner if needed**
   - Current: `IBM Personal Computer BASIC  Version A3.30`.
   - Plausible but not yet fully verified against a real PC DOS 3.30 BASICA boot.
   - Better if strict: omit the exact version line, or verify under emulator before keeping it.

## Suggested Replacement Flow

Keep total duration around 5:30 to 6:30.

1. DOS boot, date/time, comms directory.
2. Homemade carrier scan.
3. Telix set to `1200 7E1`, dial Telenet.
4. Use Telenet `MAIL`/`PHONES` lookup.
5. PC Pursuit outdial to BBS.
6. BBS Phrack/worm-report download.
7. Dial campus Unix shell.
8. From Unix shell: `who`, `finger`, `whois`, `telnet`, `ftp`, `cat`.
9. Return to Telenet/PAD or dial-in line and access VMS.
10. Final log copy screen.

## What To Preserve

- Visual style: black screen, green/amber terminal text, no scanlines, no GUI.
- Readable pacing and sparse text.
- Real modem sounds at dial/connect moments.
- Quiet instrumental bed.
- Fictional numbers and documentation IP ranges only.

