#!/bin/sh
# Package the WordPress plugin: sh wordpress/build.sh OUTPUT.zip
set -e
out=$(realpath -m "$1"); cd "$(dirname "$0")"; p=wayward-desktop
cp ../src/app.js "$p/app.js"
{ sed 's#@/fonts/#fonts/#g;s#@/#img/#g;s#^\.page{#main.page{#;s# \.page \.win# main.page .win#' ../src/style.css; cat wordpress.css; } > "$p/desktop.css"
mkdir -p "$p/fonts" "$p/img"; cp ../assets/fonts/archivo.woff2 "$p/fonts/"; cp ../assets/wall.jpg "$p/img/"
rm -f "$out"; zip -qr "$out" "$p"
