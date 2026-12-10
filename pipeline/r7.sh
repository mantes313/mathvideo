#!/bin/bash
cd "$(dirname "$0")"
VLANG=$2 manim --disable_caching -o "$1_$2.mp4" --media_dir "m7_$1_$2" shorts7.py $1 >"l5_$1_$2.txt" 2>&1 && { mkdir -p out4; cp "$(find m7_$1_$2 -name "$1_$2.mp4" -not -path '*partial*')" out4/ ; echo "OK $1 $2"; } || { echo "FAIL $1 $2"; grep -E "Error|error|Traceback" -A3 "l5_$1_$2.txt" | tail -12; }
