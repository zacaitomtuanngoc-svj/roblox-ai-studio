import json
import sys
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]
config = json.loads((root / "project.json").read_text())

expected = sys.argv[1] if len(sys.argv) > 1 else ""

if not expected or expected != config["project_id"]:
    print("PROJECT GUARD : mauvais projet.")
    sys.exit(2)

git_root = subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"],
    text=True
).strip()

if Path(git_root).resolve() != root:
    print("PROJECT GUARD : mauvais dossier Git.")
    sys.exit(2)

print("PROJECT GUARD : projet confirme.")
print("Projet :", config["project_id"])
print("Synchronisation Studio :", config["studio_sync_allowed"])
