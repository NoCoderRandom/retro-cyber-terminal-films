# Retro Cyber Terminal Films

Python-rendered terminal films about early computing, dial-up networks, Unix systems, and cybersecurity history.

This repository contains final compressed videos, source renderers, build scripts, project memory files, and documentation for making similar terminal-screen films with Codex CLI.

## Included Videos

| Project | Current video | Type | Notes |
| --- | --- | --- | --- |
| The Cuckoo's Egg, 1986-1987 | `cuckoos_egg_1986_reconstruction/cuckoos_egg_1986_reconstruction_x265.mp4` | Historical reconstruction | Lawrence Berkeley Laboratory intrusion / KGB Hack case |
| 1988 Packet Hacker | `1988_packet_hacker_reconstruction/1988_packet_hacker_reconstruction_v2_factchecked.mp4` | Historical reconstruction | Dial-up, Telenet/PC Pursuit, BBS, Unix, VMS |
| DOS 300 Baud Terminal | `dos_300baud_terminal/dos_300baud_story_long_sound_x265.mp4` | Fictional retro story | 300-baud school terminal narrative |
| Masterhacker Parody | `masterhacker_parody/masterhacker_45s_x265.mp4` | Parody | Short stylized terminal clip |
| Gibson ASCII Haxx0r | `gibson_ascii_haxx0r/gibson_haxx0r_x265.mp4` | Fictional visual | Hollywood-inspired ASCII terminal animation |
| School Dial-In Haxx0r | `school_dialin_haxx0r/school_haxx0r_x265.mp4` | Fictional visual | Old-school school-system dial-in animation |

The 1983 war-dialer render is included as source code and notes, but its existing MP4 is not tracked because the current rendered version uses a commercial soundtrack excerpt. Re-render it with redistributable audio before publishing a release.

## How The Videos Are Made

Most projects follow the same pipeline:

1. A Python script renders terminal frames with Pillow.
2. Optional Python or ffmpeg audio scripts generate modem sounds, keyboard clicks, and music beds.
3. ffmpeg assembles PNG frames and audio into MP4.
4. The final sharing copies are encoded with H.264 or x265/HEVC.

The style is intentionally simple: readable monospace text, mostly black backgrounds, period-flavored commands, and slow enough pacing for viewers to follow the story.

## Project Memory

Start with:

- `PROJECT_INDEX.md`

Each project also has a `MEMORY.md` file with its current state, important facts, outputs, and next improvement ideas. These memory files are meant to make it easy to resume work with Codex CLI later.

## Rebuilding

Requirements:

- Python 3.11 or newer
- Pillow
- ffmpeg with `libx264`; `libx265` if you want HEVC copies

Install Python dependency:

```bash
python3 -m pip install -r requirements.txt
```

Run a project build script where one exists:

```bash
bash cuckoos_egg_1986_reconstruction/build_cuckoos_egg_1986.sh
```

Some older/stylized projects currently have renderer scripts but not complete build scripts. Their `MEMORY.md` files explain the current state.

## Historical Accuracy

The documentary-style projects are built around source notes and fact-check files in their project folders. The goal is historical reconstruction, not exploit instruction.

The scripts avoid real targets and real credentials. Fictional hosts, documentation IP ranges, and fake telephone numbers are used where appropriate.

## Making Similar Videos With Codex CLI

See:

- `docs/codex-cli-workflow.md`
- `docs/prompt-recipes.md`
- `docs/historical-accuracy-checklist.md`

These documents include reusable prompts for asking Codex CLI to create similar retro terminal films while keeping them sourced, period-aware, and safe.

## License And Media

See:

- `LICENSE`
- `MEDIA_LICENSE.md`

Code and documentation are MIT licensed. Rendered videos and bundled third-party audio have separate attribution and license notes.
