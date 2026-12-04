#!/bin/bash
# Paruošia aplinką (Ubuntu/Debian). Paleisk: bash setup.sh
set -e
sudo apt-get update -q
sudo apt-get install -y -q ffmpeg libpango1.0-dev pkg-config texlive-latex-extra texlive-fonts-recommended dvisvgm
pip install --break-system-packages manim scipy pillow numpy
mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f
echo "Paruošta."

# Kokoro-82M (anglų balsas be kreditų, Apache-2.0)
pip install --break-system-packages kokoro-onnx soundfile
mkdir -p /home/claude/kokoro
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f /home/claude/kokoro/$f ] || curl -sL -o /home/claude/kokoro/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f
done
