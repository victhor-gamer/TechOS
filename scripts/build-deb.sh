#!/bin/sh
set -eu

ROOT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
OUTPUT_DIR="$ROOT_DIR/build"

command -v dpkg-deb >/dev/null 2>&1 || {
    echo "Error: dpkg-deb is required." >&2
    exit 1
}

build_package() {
    name="$1"
    version="$2"
    source="$3"
    package="$ROOT_DIR/packages/$name"
    stage="$OUTPUT_DIR/$name"

    [ -f "$source" ] || {
        echo "Error: source not found: $source" >&2
        exit 1
    }

    rm -rf "$stage"
    mkdir -p "$stage/DEBIAN" "$stage/usr/bin" "$stage/usr/lib/$name" "$stage/usr/share/applications"
    cp -R "$package/DEBIAN/." "$stage/DEBIAN/"
    cp "$package/usr/bin/$name" "$stage/usr/bin/"
    cp "$package/usr/share/applications/$name.desktop" "$stage/usr/share/applications/"
    cp "$source" "$stage/usr/lib/$name/"
    chmod 0755 "$stage/usr/bin/$name"
    dpkg-deb --root-owner-group --build "$stage" "$OUTPUT_DIR/${name}_${version}_all.deb"
    echo "Package created: $OUTPUT_DIR/${name}_${version}_all.deb"
}

mkdir -p "$OUTPUT_DIR"
build_package techos-welcome 0.1.0 "$ROOT_DIR/apps/techos-welcome/src/techos_welcome.py"
build_package techos-help 0.1.0 "$ROOT_DIR/apps/techos-help/src/techos_help.py"
