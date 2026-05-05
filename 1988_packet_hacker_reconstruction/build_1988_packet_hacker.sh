#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ASSET_ROOT="$(cd "$ROOT/.." && pwd)/audio_assets"
FRAMES_DIR="/tmp/packet_hacker_1988_frames"
VIDEO="$ROOT/1988_packet_hacker_reconstruction_v2_factchecked.mp4"
AUDIO="$ROOT/audio_1988_packet_hacker_v2_factchecked.wav"
MODEM_ASSET="${MODEM_ASSET:-$ASSET_ROOT/dial_up_modem_noises.ogg}"
MUSIC_ASSET="${MUSIC_ASSET:-$ASSET_ROOT/driving_to_the_night_frank_schroeter.ogg}"
TMP_MODEM="$ROOT/.tmp_modem_48k.wav"
TMP_MUSIC="$ROOT/.tmp_music_48k.wav"

mkdir -p "$ROOT"

python3 "$ROOT/render_1988_packet_hacker.py" --out-dir "$FRAMES_DIR"

if [ -f "$MODEM_ASSET" ]; then
  ffmpeg -y \
    -i "$MODEM_ASSET" \
    -ac 1 \
    -ar 48000 \
    -sample_fmt s16 \
    "$TMP_MODEM"
else
  echo "missing modem asset: $MODEM_ASSET"
  exit 1
fi

if [ -f "$MUSIC_ASSET" ]; then
  ffmpeg -y \
    -stream_loop -1 \
    -i "$MUSIC_ASSET" \
    -t 330 \
    -af "afade=t=in:st=0:d=8,afade=t=out:st=312:d=18" \
    -ac 1 \
    -ar 48000 \
    -sample_fmt s16 \
    "$TMP_MUSIC"
  python3 "$ROOT/make_1988_packet_audio.py" \
    --modem "$TMP_MODEM" \
    --music "$TMP_MUSIC" \
    --output "$AUDIO"
else
  echo "missing music asset: $MUSIC_ASSET"
  python3 "$ROOT/make_1988_packet_audio.py" \
    --modem "$TMP_MODEM" \
    --output "$AUDIO"
fi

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

echo "wrote $VIDEO"
