#!/bin/bash
cd "$(dirname "$0")"
VLANG=$2 manim --disable_caching -o "$1_$2.mp4" --media_dir "m3_$1_$2" shorts3.py $1 >"l3_$1_$2.txt" 2>&1 && { cp "$(find m3_$1_$2 -name "$1_$2.mp4" -not -path '*partial*')" out3/ ; echo "OK $1 $2"; } || { echo "FAIL $1 $2"; grep -E "Error|error" "l3_$1_$2.txt" | tail -5; }
