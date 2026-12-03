#!/usr/bin/env bash
# One-shot setup of all UnMasked toolchain repos in a fresh Claude workspace.
# Usage: bash bootstrap.sh   (installs into ~/unmasked-tools)
set -u
D="${HOME}/unmasked-tools";mkdir -p "$D";cd "$D"
pip install -q --break-system-packages yt-dlp numpy opencv-python-headless pillow scipy 2>&1 | tail -1
clone(){ [ -d "$2" ] || git clone -q --depth 1 "$1" "$2" 2>&1 | tail -1; }
clone https://github.com/bradautomates/claude-video.git claude-video          # /watch: frames + transcript of local videos
clone https://github.com/Jakeschincariol/youtube-agent-skill yt-agent-skill   # the 11 yt-* skills + hookscore/title/chapters helpers
clone https://github.com/HamSanders/soundbox.git soundbox                     # Mirli: needs Hugging Face + GPU, run on the user's PC
clone https://github.com/QwenLM/Qwen2-Audio.git Qwen2-Audio                   # needs Hugging Face + GPU, not usable in cloud
( cd claude-video/skills/watch && python3 scripts/setup.py --engine local --backend none --detail balanced >/dev/null 2>&1 && echo "watch ready" )
[ -d soundbox/node_modules ] || ( cd soundbox && npm install --no-audit --no-fund >/dev/null 2>&1 && echo "soundbox deps ready" )
echo "WATCH: python3 $D/claude-video/skills/watch/scripts/watch.py --no-whisper --detail efficient <local-video.mp4>"
echo "YT helpers: $D/yt-agent-skill/skills/yt-script/hookscore.py"
