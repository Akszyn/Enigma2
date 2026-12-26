#!/bin/sh
set -e
DIR=/usr/lib/enigma2/python/Plugins/Extensions/NightDarkStandby
mkdir -p "$DIR"
wget -O "$DIR/plugin.py" https://raw.githubusercontent.com/Akszyn/Enigma2/main/source/nightdarkstandby/plugin.py
touch "$DIR/__init__.py"
echo "NightDarkStandby zainstalowana. Zrestartuj GUI dekodera."
