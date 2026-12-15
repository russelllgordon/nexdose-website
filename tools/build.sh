#!/bin/sh
# Regenerates every page from the Python templates in this folder.
cd "$(dirname "$0")" && for f in home updates plus howto support rest landing guides printable_page russipies welcome go; do python3 "$f.py" || exit 1; done
