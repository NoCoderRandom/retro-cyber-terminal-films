#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ASSET_ROOT="$(cd "$ROOT/.." && pwd)/audio_assets"
FRAMES_DIR="/tmp/war_dialer_1983_frames"
SYNTH_AUDIO="$ROOT/audio_1983_retro_synth.wav"
VIDEO="$ROOT/1983_retro_war_dialer_1983.mp4"
AUDIO="$ROOT/audio_1983_war_dialer.wav"
MODEM_ASSET="${MODEM_ASSET:-$ASSET_ROOT/dial_up_modem_noises.ogg}"
FALLBACK_MUSIC="$ASSET_ROOT/driving_to_the_night_frank_schroeter.ogg"
MUSIC_ASSET="${MUSIC_ASSET:-}"
INTRO_MUSIC_ASSET="${INTRO_MUSIC_ASSET:-}"
BED_MUSIC_ASSET="${BED_MUSIC_ASSET:-$FALLBACK_MUSIC}"
TMP_MODEM="$ROOT/.tmp_modem_48k.wav"
TMP_INTRO_MUSIC="$ROOT/.tmp_intro_music_48k.wav"
TMP_BED_MUSIC="$ROOT/.tmp_bed_music_48k.wav"
MUSIC_ARGS=()

mkdir -p "$ROOT"

python3 "$ROOT/render_retro_dialer_1983.py"

if [ ! -f "$MODEM_ASSET" ]; then
  echo "missing asset: $MODEM_ASSET"
  exit 1
fi

if [ -n "$MUSIC_ASSET" ]; then
  BED_MUSIC_ASSET="$MUSIC_ASSET"
fi

# Normalize asset format for the Python mixer.
ffmpeg -y \
  -i "$MODEM_ASSET" \
  -ac 1 \
  -ar 48000 \
  -sample_fmt s16 \
  "$TMP_MODEM"

if [ -n "$INTRO_MUSIC_ASSET" ] && [ -f "$INTRO_MUSIC_ASSET" ]; then
  ffmpeg -y \
    -stream_loop -1 \
    -i "$INTRO_MUSIC_ASSET" \
    -t 300 \
    -af "afade=t=in:st=0:d=4,afade=t=out:st=292:d=8" \
    -ac 1 \
    -ar 48000 \
    -sample_fmt s16 \
    "$TMP_INTRO_MUSIC"
  MUSIC_ARGS+=(--intro-music "$TMP_INTRO_MUSIC")
elif [ -n "$INTRO_MUSIC_ASSET" ]; then
  echo "missing intro music asset: $INTRO_MUSIC_ASSET"
fi

if [ ! -f "$BED_MUSIC_ASSET" ] && [ -f "$FALLBACK_MUSIC" ]; then
  BED_MUSIC_ASSET="$FALLBACK_MUSIC"
fi

if [ -f "$BED_MUSIC_ASSET" ]; then
  ffmpeg -y \
    -stream_loop -1 \
    -i "$BED_MUSIC_ASSET" \
    -t 300 \
    -af "afade=t=in:st=0:d=4,afade=t=out:st=292:d=8" \
    -ac 1 \
    -ar 48000 \
    -sample_fmt s16 \
    "$TMP_BED_MUSIC"
  MUSIC_ARGS+=(--bed-music "$TMP_BED_MUSIC")
else
  echo "missing bed music asset: $BED_MUSIC_ASSET"
fi

if [ "${#MUSIC_ARGS[@]}" -gt 0 ]; then
  python3 "$ROOT/make_retro_dialer_audio.py" \
    --modem "$TMP_MODEM" \
    "${MUSIC_ARGS[@]}" \
    --output "$SYNTH_AUDIO"
else
  echo "falling back to modem and keyboard audio only (no music)"
  python3 "$ROOT/make_retro_dialer_audio.py" \
    --modem "$TMP_MODEM" \
    --output "$SYNTH_AUDIO"
fi

cp "$SYNTH_AUDIO" "$AUDIO"

ffmpeg -y \
  -r 24 \
  -f image2 \
  -start_number 0 \
  -i "$FRAMES_DIR/frame_%05d.png" \
  -i "$AUDIO" \
  -c:v libx264 \
  -pix_fmt yuv420p \
  -preset medium \
  -crf 18 \
  -c:a aac \
  -b:a 192k \
  -shortest \
  "$VIDEO"

rm -f "$TMP_MODEM"
rm -f "$TMP_INTRO_MUSIC" "$TMP_BED_MUSIC"

echo "wrote $VIDEO"
