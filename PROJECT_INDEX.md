# Haxx0r Video Project Index

Last updated: 2026-05-05

This folder is organized by video project. Each project folder should contain a `MEMORY.md` file with the current status, final outputs, source scripts, and next improvement ideas.

Repository documentation:

- `README.md`: public-facing overview.
- `MEDIA_LICENSE.md`: media/audio attribution and licensing notes.
- `docs/codex-cli-workflow.md`: how to make similar videos with Codex CLI.
- `docs/prompt-recipes.md`: reusable prompts for similar terminal-video projects.
- `docs/historical-accuracy-checklist.md`: checklist for documentary-style accuracy.
- `docs/repository-layout.md`: how this repo is organized.
- `docs/reddit-and-publishing.md`: publishing and Reddit notes.

## Historical / Documentary Projects

### Cuckoo's Egg 1986 Reconstruction

- Folder: `cuckoos_egg_1986_reconstruction`
- Memory: `cuckoos_egg_1986_reconstruction/MEMORY.md`
- Current final: `cuckoos_egg_1986_reconstruction/cuckoos_egg_1986_reconstruction.mp4`
- Smaller x265: `cuckoos_egg_1986_reconstruction/cuckoos_egg_1986_reconstruction_x265.mp4`
- Status: 15-minute corrected historical cut rendered.
- Main next concern: further polish exact `movemail` root-run utility path if a stronger source is found.

### 1988 Packet Hacker Reconstruction

- Folder: `1988_packet_hacker_reconstruction`
- Memory: `1988_packet_hacker_reconstruction/MEMORY.md`
- Current final: `1988_packet_hacker_reconstruction/1988_packet_hacker_reconstruction.mp4`
- Fact-checked version: `1988_packet_hacker_reconstruction/1988_packet_hacker_reconstruction_v2_factchecked.mp4`
- Status: good historical direction; has detailed fact-check working memory.
- Main next concern: avoid direct home-DOS telnet unless framed as networked PC/SLIP/Ethernet.

### 1983 War Dialer Retro

- Folder: `1983_war_dialer_retro`
- Memory: `1983_war_dialer_retro/MEMORY.md`
- Current final candidate: `1983_war_dialer_retro/1983_retro_war_dialer_1983.audiofix2.mp4`
- Status: early-1980s dial-up / BBS / carrier-scan retro piece.

## Fictional / Parody Projects

### Masterhacker Parody

- Folder: `masterhacker_parody`
- Memory: `masterhacker_parody/MEMORY.md`
- Current outputs: 45-second and 2-minute versions.
- Status: parody / stylized terminal video.

### DOS 300 Baud Terminal

- Folder: `dos_300baud_terminal`
- Memory: `dos_300baud_terminal/MEMORY.md`
- Current outputs: short terminal and longer story versions.
- Status: fictional school-dial-in / 300-baud terminal story.

### Gibson ASCII Haxx0r

- Folder: `gibson_ascii_haxx0r`
- Memory: `gibson_ascii_haxx0r/MEMORY.md`
- Current output: `gibson_ascii_haxx0r/gibson_haxx0r_x265.mp4`
- Status: short fictional "Gibson" mainframe terminal animation.

### School Dial-In Haxx0r

- Folder: `school_dialin_haxx0r`
- Memory: `school_dialin_haxx0r/MEMORY.md`
- Current output: `school_dialin_haxx0r/school_haxx0r_x265.mp4`
- Status: fictional old-school school-system dial-in animation.

## Shared Assets

- Shared audio assets: `audio_assets`
- Do not move shared assets without updating helper scripts.
- Render frame directories are generally under `/tmp`.

## Resume Workflow

1. Open this index.
2. Open the target project's `MEMORY.md`.
3. Read any linked fact-check or reference files listed there.
4. Make a new output file instead of overwriting saved historical versions unless explicitly requested.
