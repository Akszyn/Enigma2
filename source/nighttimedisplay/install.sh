#!/bin/sh
set -e
DIR=/usr/lib/enigma2/python/Plugins/Extensions/NighttimeDisplay
mkdir -p "$DIR"
wget -O "$DIR/plugin.py" https://raw.githubusercontent.com/Akszyn/Enigma2/main/source/nighttimedisplay/plugin.py
touch "$DIR/__init__.py"
echo "NighttimeDisplay zainstalowana. Zrestartuj GUI dekodera."
