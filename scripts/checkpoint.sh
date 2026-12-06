#!/bin/bash
set -e

cd "$(dirname "$0")/.."

python3 scripts/project-guard.py roblox-ai-studio

echo "Modifications actuelles :"
git status --short

echo "Dernieres sauvegardes :"
git log -5 --oneline

echo "Checkpoint : verification terminee."
echo "Valider les fichiers avant de creer un commit."
