# Creating Similar Videos With Codex CLI

This workflow is for making historical or fictional terminal-screen films with Codex CLI.

## 1. Start With A Project Folder

Create one folder per video:

```bash
mkdir my_terminal_film
cd my_terminal_film
```

Ask Codex to create:

- a Python renderer,
- a build script,
- a `MEMORY.md` file,
- a source/fact-check note file,
- a final x265 encode command.

## 2. Ask For A Historical Spine First

For documentary-style films, start with research before visuals:

```text
Create a sourced historical outline for a 6-minute terminal-screen reconstruction about [topic].
Use period-accurate computing details.
Separate confirmed facts from reconstructed composite scenes.
Avoid real credentials, real targets, or copy-paste exploit payloads.
Create MEMORY.md and SOURCES.md before writing the renderer.
```

## 3. Build The Renderer

A reliable Python/Pillow renderer usually has:

- constants for width, height, fps, and duration,
- an event/timeline model,
- line wrapping,
- typed text animation,
- per-line color rules,
- deterministic random seeds where visual noise is used,
- an output directory under `/tmp`.

Prompt:

```text
Implement a Python/Pillow terminal renderer for this outline.
Use a readable monospace font, black background, amber/green/blue text,
typed commands, instant log lines, and clear scene changes.
Render PNG frames to /tmp/[project]_frames.
Keep all text within 80-90 columns and 24-25 rows.
```

## 4. Build Audio

Use redistributable audio only. Keep music low so terminal text remains the focus.

Prompt:

```text
Add an audio builder for this terminal film.
Use a public-domain modem sound if available, procedural keyboard clicks,
quiet room hum, sparse beeps, and a low CC-licensed music bed.
Generate a WAV for ffmpeg. Avoid copyrighted commercial music.
Document every audio source in AUDIO_ATTRIBUTION.md.
```

## 5. Assemble With ffmpeg

Typical encode command:

```bash
ffmpeg -y \
  -r 24 \
  -f image2 \
  -start_number 0 \
  -i /tmp/my_terminal_film_frames/frame_%05d.png \
  -i audio.wav \
  -c:v libx264 \
  -pix_fmt yuv420p \
  -preset medium \
  -crf 18 \
  -c:a aac \
  -b:a 192k \
  my_terminal_film.mp4
```

Smaller HEVC copy:

```bash
ffmpeg -y \
  -i my_terminal_film.mp4 \
  -c:v libx265 \
  -preset slow \
  -crf 30 \
  -pix_fmt yuv420p \
  -tag:v hvc1 \
  -c:a aac \
  -b:a 96k \
  -movflags +faststart \
  my_terminal_film_x265.mp4
```

## 6. Verify Before Sharing

Use:

```bash
ffprobe -v error -show_entries format=duration,size,bit_rate -of default=noprint_wrappers=1 my_terminal_film_x265.mp4
ffmpeg -hide_banner -i my_terminal_film_x265.mp4 -af volumedetect -f null -
```

Extract spot-check frames:

```bash
ffmpeg -y -ss 00:01:00 -i my_terminal_film_x265.mp4 -frames:v 1 -update 1 /tmp/check_0100.png
```

## 7. Preserve Project Memory

At the end of each session, ask Codex:

```text
Update MEMORY.md with the current final files, exact durations, source status,
known accuracy risks, and next improvement ideas.
```
