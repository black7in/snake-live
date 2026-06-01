#!/bin/bash
set -e

DISPLAY_NUM=99
DISPLAY_SIZE="${DISPLAY_WIDTH:-720}x${DISPLAY_HEIGHT:-1280}"

# Virtual display
Xvfb :${DISPLAY_NUM} -screen 0 ${DISPLAY_SIZE}x24 &
export DISPLAY=:${DISPLAY_NUM}
sleep 1

# Game
python src/main.py &
GAME_PID=$!
sleep 2

# Stream to TikTok
ffmpeg \
  -f x11grab \
  -framerate ${STREAM_FPS:-30} \
  -video_size ${DISPLAY_SIZE} \
  -i :${DISPLAY_NUM} \
  -f lavfi -i anullsrc=r=44100:cl=stereo \
  -c:v libx264 -preset veryfast -tune zerolatency \
  -maxrate 2500k -bufsize 5000k \
  -pix_fmt yuv420p -g 60 \
  -c:a aac -b:a 128k -ar 44100 \
  -f flv "rtmp://push.tiktok.com/live/${STREAM_KEY}"

wait $GAME_PID
