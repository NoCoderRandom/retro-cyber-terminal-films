# Project Memory: Cuckoo's Egg 1986 Reconstruction

Last updated: 2026-05-05

## Purpose

Historical terminal reconstruction of Clifford Stoll's Cuckoo's Egg / KGB Hack investigation at Lawrence Berkeley Laboratory, 1986-1987.

## Current Status

- 15-minute documentary cut completed and rendered.
- Project MP4: `cuckoos_egg_1986_reconstruction.mp4`
- Smaller HEVC copy: `cuckoos_egg_1986_reconstruction_x265.mp4`
- Local copies may exist outside the repository and are not tracked.

## Current Render Facts

- Duration: about `899.99s`
- Video: 1280x720, 24 fps
- H.264 size: about 32 MB
- x265 size: about 17 MB
- Audio peak: about `-13.6 dB`

## Key Corrections Already Done

- Removed unsupported exact `Fri Aug 1 1986` discovery date.
- Replaced `Hunter Hedges` with `Hunter`.
- Removed unsupported `dockmaster`, `white-sands`, `DBP`, `grep -ir`, `2>/dev/null`, `monitor -...`, `run.daily`, and `ps -aux`.
- Reworked GNU Emacs `movemail` scene around the documented mechanics: setuid-root helper, prepared shell script, move/rename into system space, later root-run periodic utility.
- Added SDINET, January 16 1987 first SDINET attempt, June 23 1987 trace, June 27 1987 search, and February 15 1990 conviction summary.

## Main Source Files

- Renderer: `render_cuckoos_egg_1986.py`
- Build script: `build_cuckoos_egg_1986.sh`
- Audio source: `audio_cuckoos_egg_1986.wav`
- Timeline: `SCREENPLAY_TIMELINE.md`
- Research: `RESEARCH_NOTES.md`
- Corrections/fact-check: `TOMORROW_CORRECTIONS_AND_FACTCHECK.md`
- Command audit: `COMMAND_FACT_CHECK.md`

## Sources To Reopen

- Clifford Stoll, CACM 1988, "Stalking the Wily Hacker"
- GNU Emacs FAQ / older mirrors for `movemail`
- 4.3BSD `cron`, `find`, and related manuals
- Heise KGB Hack / Urmel articles
- LA Times February 15 1990 conviction report
- Guinness "first documented cyber-espionage" entry

## Next Improvement Ideas

- Verify exact `movemail` target utility/path from the book or primary technical notes. Current cut keeps the path intentionally vague.
- Consider replacing `/usr/lib/periodic/...` with even more source-safe wording if challenged.
- Add a source appendix or README for Reddit/YouTube description text.
- If making a v2, render to a new filename rather than overwriting the current final.
