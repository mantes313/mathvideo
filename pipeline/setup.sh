#!/bin/bash
# Paruošia aplinką (Ubuntu/Debian). Paleisk: bash setup.sh
set -e
sudo apt-get update -q
sudo apt-get install -y -q ffmpeg libpango1.0-dev pkg-config texlive-latex-extra texlive-fonts-recommended dvisvgm
pip install --break-system-packages manim scipy pillow numpy
mkdir -p ~/.fonts && cp fonts/*.ttf ~/.fonts/ && fc-cache -f
echo "Paruošta."
