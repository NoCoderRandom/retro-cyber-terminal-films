# Prompt Recipes

These prompts are designed for Codex CLI. They aim for the same vibe as this repository: terminal-screen films, retro computing, historical care, and readable technical detail.

## Historical Cybersecurity Reconstruction

```text
Create a 6-8 minute historical terminal reconstruction of [case/event].
Use Python and Pillow to render terminal frames, then ffmpeg to encode MP4.

Requirements:
- Start by creating RESEARCH_NOTES.md and MEMORY.md.
- Use period-accurate commands, file paths, tools, modem speeds, and network terms.
- Clearly separate confirmed facts from reconstructed composite scenes in the notes.
- Use fictional hostnames, documentation IP ranges, and fake phone numbers on screen.
- Do not include real credentials, real targets, modern exploit frameworks, or copy-paste exploit payloads.
- Use no ssh/sudo/nmap/Metasploit/CVE wording unless the period specifically supports it.
- Use a black terminal background, readable monospace text, and restrained green/amber/blue colors.
- Add a build script and an x265 encode target.
- Verify duration, audio level, and sample frames before finishing.
```

## 1980s Dial-Up / BBS Film

```text
Make a 3-minute 1980s dial-up BBS terminal film.
It should feel like a real DOS communications session, not a modern hacker UI.

Include:
- DOS prompt and modem setup.
- Hayes AT commands.
- 1200 or 2400 baud connection.
- BBS login, message areas, file listings, and XMODEM transfer.
- Public-domain modem audio, keyboard clicks, and low CC-licensed background music.

Avoid:
- modern internet tools,
- real phone numbers,
- real credentials,
- later 1990s scanner tools,
- exaggerated Hollywood interfaces.
```

## Unix Incident Response / Log Review

```text
Create a terminal-only incident-response reconstruction set on a period Unix system.
Use historically plausible commands such as who, finger, last, lastcomm, sa, ac, ps aux, find, grep, cat, more, telnet, ftp.

Do not use modern Linux paths like /var/log/auth.log unless the story is modern.
Do not use sudo, ssh, nmap, Python exploit scripts, or current security products.

The film should alternate between:
- attacker-visible terminal activity,
- administrator log review,
- operator notes,
- network trace coordination.

Keep commands readable and non-operational where exploit mechanics appear.
```

## Fictional Retro Terminal Story

```text
Create a fictional 2-minute retro terminal story with a 1980s computer feel.
It should be safe and obviously fictional, using fake systems and fake numbers.

Use:
- Python/Pillow renderer,
- typed terminal events,
- modem connect sounds,
- sparse keyboard clicks,
- x265 final encode.

Create a README, MEMORY.md, and AUDIO_ATTRIBUTION.md.
```

## Codex Maintenance Prompt

Use this after a long editing session:

```text
Update the project documentation.
Add or revise MEMORY.md, source notes, build instructions, and a final verification section.
List current output files, durations, codecs, file sizes, and known accuracy risks.
Do not delete old renders unless I explicitly ask.
```

## Fact-Check Prompt

```text
Review this terminal-video project for historical accuracy.
Prioritize:
- commands that are too modern,
- unsupported exact dates,
- unsupported real names or hostnames,
- shell syntax mismatches,
- anachronistic tools,
- unsafe exploit detail.

Write a corrections file with:
- confirmed facts to keep,
- required changes,
- uncertain items,
- source links,
- render/build notes.
```
