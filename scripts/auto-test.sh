#!/bin/bash

set -e

cd "$(dirname "$0")/.."

echo "=== ROBLOX AI STUDIO : AUTO TEST ==="

if [ ! -d src ] || [ ! -f default.project.json ]; then
    echo "Ce dossier ne contient pas de jeu Rojo."
    exit 1
fi

echo "[1/3] Verification StyLua"
stylua --syntax Luau --check src

echo "[2/3] Analyse Selene"
selene src

echo "[3/3] Compilation Rojo"
mkdir -p build
rojo build default.project.json -o build/test.rbxl

echo "=== VERIFICATIONS REUSSIES ==="
