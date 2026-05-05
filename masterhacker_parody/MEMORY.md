# Project Memory: Masterhacker Parody

Last updated: 2026-05-05

## Purpose

Stylized/parody terminal videos for r/masterhacker-style posting. This is not meant to be historically strict.

## Current Outputs

- `masterhacker_45s_h264.mp4`
- `masterhacker_45s_x265.mp4`
- `masterhacker_2min_h264.mp4`

## Main Source Files

- `render_masterhacker_45s.py`
- `render_masterhacker_2min.py`
- `render_masterhacker_5min.py`
- `make_masterhacker_45s_beeps.py`
- `make_masterhacker_2min_beeps.py`
- `make_masterhacker_5min_beeps.py`

## Notes

- Files were moved here from the top-level `haxx0r_video` folder on 2026-05-05.
- Audio helper scripts were patched to write to the shared top-level `audio_assets` folder.
- Attribution files:
  - `masterhacker_45s_ATTRIBUTION.txt`
  - `masterhacker_2min_ATTRIBUTION.txt`

## Next Improvement Ideas

- Add a small build script so the frame render, audio, and encode steps are repeatable.
- Keep this separate from documentary projects to avoid mixing parody details into historical reconstructions.
