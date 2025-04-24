#!/usr/bin/env bash

set -eu

SRC="app/pwa-manifest.json"
DEST="api/funkwhale_api/instance/pwa-manifest.json"

cp "$SRC" "$DEST"
