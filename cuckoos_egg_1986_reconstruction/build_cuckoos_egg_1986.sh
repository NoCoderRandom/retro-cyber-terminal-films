#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ASSET_ROOT="$(cd "$ROOT/.." && pwd)/audio_assets"
FRAMES_DIR="/tmp/cuckoos_egg_1986_frames_900"
VIDEO="$ROOT/cuckoos_egg_1986_reconstruction.mp4"
AUDIO="$ROOT/audio_cuckoos_egg_1986.wav"
DURATION=900
MODEM_ASSET="${MODEM_ASSET:-$ASSET_ROOT/dial_up_modem_noises.ogg}"
MUSIC_ASSET="${MUSIC_ASSET:-$ASSET_ROOT/driving_to_the_night_frank_schroeter.ogg}"
TMP_MODEM="$ROOT/.tmp_modem_48k.wav"
TMP_MUSIC="$ROOT/.tmp_music_48k.wav"

mkdir -p "$ROOT"

python3 "$ROOT/render_cuckoos_egg_1986.py" --out-dir "$FRAMES_DIR"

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
    -t "$DURATION" \
    -af "afade=t=in:st=0:d=12,afade=t=out:st=872:d=28" \
    -ac 1 \
    -ar 48000 \
    -sample_fmt s16 \
    "$TMP_MUSIC"
  ffmpeg -y \
    -i "$TMP_MUSIC" \
    -i "$TMP_MODEM" \
    -i "$TMP_MODEM" \
    -filter_complex "[0:a]volume=0.240[m];[1:a]atrim=0:5.2,volume=0.450,adelay=200|200[mod0];[2:a]atrim=0:9.0,volume=0.340,adelay=69350|69350[mod1];[m][mod0][mod1]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.85[a]" \
    -map "[a]" \
    -ar 48000 \
    -ac 2 \
    -sample_fmt s16 \
    "$AUDIO"
else
  echo "missing music asset: $MUSIC_ASSET"
  ffmpeg -y \
    -f lavfi \
    -i "anullsrc=r=48000:cl=stereo:d=$DURATION" \
    -i "$TMP_MODEM" \
    -filter_complex "[0:a]volume=0.0[base];[1:a]atrim=0:9.0,volume=0.340,adelay=69350|69350[mod1];[base][mod1]amix=inputs=2:duration=first:normalize=0[a]" \
    -map "[a]" \
    -ar 48000 \
    -ac 2 \
    -sample_fmt s16 \
    "$AUDIO"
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
