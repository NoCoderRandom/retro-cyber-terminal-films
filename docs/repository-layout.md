# Repository Layout

## Top Level

- `README.md`: project overview and quick start.
- `PROJECT_INDEX.md`: map of all video projects.
- `requirements.txt`: Python dependency list.
- `MEDIA_LICENSE.md`: video/audio licensing and attribution.
- `docs/`: workflow, prompt, and accuracy guidance.
- `audio_assets/`: small redistributable source audio assets.

## Project Folders

Each project should contain:

- `MEMORY.md`: current state and next steps.
- `render_*.py`: Python/Pillow frame renderer.
- `make_*audio*.py`: audio builder where applicable.
- `build_*.sh`: repeatable render/build script where available.
- `AUDIO_ATTRIBUTION.md` or attribution text.
- final tracked MP4 if redistributable.

## Generated Files

Generated files are mostly ignored:

- PNG frame sequences,
- WAV intermediates,
- temporary ffmpeg files,
- `__pycache__`,
- old MP4 variants.

The repository intentionally tracks only selected final videos to keep GitHub size reasonable.
