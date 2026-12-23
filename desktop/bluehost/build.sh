#!/bin/sh
# Package the site as an uploadable WordPress plugin: sh bluehost/build.sh OUTPUT.zip
set -e
out=$(realpath -m "$1"); cd "$(dirname "$0")"; t=$(mktemp -d)
cp -r wayward-site "$t/"; cp -r ../dist "$t/wayward-site/site"
rm -f "$out"; (cd "$t" && zip -qr "$out" wayward-site); rm -rf "$t"
