# Project Memory: 1988 Packet Hacker Reconstruction

Last updated: 2026-05-05

## Purpose

Historically grounded reconstruction of late-1980s dial-up hacker workflows: DOS communications software, Telenet/PC Pursuit, BBS/Phrack culture, Unix shells, and VMS access.

## Current Status

- Current MP4: `1988_packet_hacker_reconstruction.mp4`
- Saved v1: `1988_packet_hacker_reconstruction_v1_saved.mp4`
- Fact-checked cut: `1988_packet_hacker_reconstruction_v2_factchecked.mp4`
- Duration noted in working memory: about 5:30.

## Main Source Files

- Renderer: `render_1988_packet_hacker.py`
- Build script: `build_1988_packet_hacker.sh`
- Audio helper: `make_1988_packet_audio.py`
- Detailed memory: `FACT_CHECK_WORKING_MEMORY.md`
- Correction plan: `V2_CORRECTION_PLAN.md`
- References: `reference_1988_packet_hacker_reconstruction.md`

## Important Historical Notes

- User direction: make this documentary-style, not pure parody.
- Direct DOS `telnet` from a home modem is the major realism risk. It is only realistic with Ethernet, SLIP, packet driver, campus network, or similar TCP/IP setup.
- Stronger period workflow: dial into Telenet/PAD/BBS/Unix shell first, then run `telnet`, `ftp`, `finger`, and `whois` from the remote shell.
- Telenet local dial-up should be shown as `1200 7E1`.
- Do not add ToneLoc, THC-Scan, SATAN, Nmap, John, L0phtCrack, or later 1990s tools.

## Next Improvement Ideas

- Re-open `FACT_CHECK_WORKING_MEMORY.md` before editing.
- If correcting again, make a new versioned output rather than deleting saved versions.
- Improve VMS access path through PAD/direct dial-in instead of Unix `telnet`, unless explicitly framed as a TCP/IP-equipped host.
- Fix Telix/Procomm script naming: Telix SALT `.SLT`/`.SLC` vs Procomm Plus `.ASP`.
