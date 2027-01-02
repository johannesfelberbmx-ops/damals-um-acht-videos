#!/bin/bash
# Richtet eine frische Umgebung ein (Schrift, Stimme, Sprachpruefung)
set -e; cd "$(dirname "$0")"; D=${DUA_TTS:-$HOME/dua-tts}; mkdir -p "$D" ~/.fonts
pip install --break-system-packages -q numpy cairocffi sherpa-onnx
cp kit/YoungSerif.ttf ~/.fonts/ && fc-cache -f
G=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -d "$D/sherpa-onnx-supertonic-3-tts-int8-2026-05-11" ] || curl -fsSL $G/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C "$D"
[ -d "$D/sherpa-onnx-whisper-small" ] || curl -fsSL $G/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C "$D"
which ffmpeg >/dev/null || { echo "ffmpeg fehlt"; exit 1; }
echo "Bereit. Stimme in $D"
