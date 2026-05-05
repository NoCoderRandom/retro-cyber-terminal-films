# Historical Accuracy Checklist

Use this checklist before calling a terminal film "historical" or "documentary-style."

## Timeline

- Use exact dates only when a reliable source supports them.
- If the source says only a month or year, show only that granularity.
- Separate investigation windows from later searches, arrests, trials, and convictions.

## Names And Places

- Do not turn a handle, password, clue, or rumor into a full real name.
- Use period-correct institution names.
- Avoid real hostnames unless sourced.
- Prefer generic labels for reconstructed composite scenes.

## Commands

- Check the operating system and shell.
- Avoid modern commands and paths in period scenes.
- Keep shell syntax consistent:
  - csh-style prompts: `%`
  - Bourne/root shell prompts: `$` or `#`
- Avoid modern tools unless the film is modern.

## Networking

- Use period-correct speeds, terminal settings, and network paths.
- Dial-up home users normally reached BBSs, PADs, commercial services, or shell accounts before using Internet tools.
- Direct DOS TCP/IP tools are plausible only with Ethernet, SLIP, packet drivers, or another real TCP/IP link.

## Safety

- Do not include live targets, real credentials, or operational exploit payloads.
- Use fictional phone numbers and documentation IP ranges.
- Reconstruct mechanics at a documentary level, not as a how-to.

## Media

- Use public-domain, CC-licensed, generated, or otherwise redistributable audio.
- Keep an attribution file beside every rendered video.
- Avoid commercial soundtrack excerpts in files intended for public repositories.

## Verification

Before publishing:

- Run Python syntax checks.
- Render a complete MP4.
- Run `ffprobe` for duration and codec.
- Run `volumedetect` for audio peak.
- Extract frames from early, middle, and late sections.
- Update `MEMORY.md`.
