#!/bin/sh
set -e
DIR=/usr/lib/enigma2/python/Plugins/Extensions/DarkStandby
mkdir -p "$DIR"
wget -O "$DIR/plugin.py" https://raw.githubusercontent.com/Akszyn/Enigma2/main/source/darkstandby/plugin.py
touch "$DIR/__init__.py"
echo "DarkStandby zainstalowana. Zrestartuj GUI dekodera."
