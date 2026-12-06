import re
import sys
import json
import shutil
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[1]

if len(sys.argv) != 2:
    sys.exit("Indiquer le nom du jeu.")

name = sys.argv[1].strip()
slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")

if not slug:
    sys.exit("Nom invalide.")

target = root.parent / slug

if target.exists():
    sys.exit("Projet existant : aucune modification.")

target.mkdir()

for folder in ["src", "assets", "tests", "docs", ".claude/hooks"]:
    (target / folder).mkdir(parents=True, exist_ok=True)

shutil.copytree(root / "templates/memory", target / "memory")

for file in ["CLAUDE.md", "selene.toml", ".gitignore"]:
    shutil.copy2(root / file, target / file)

for file in ["TOOLS.md", "COORDINATION.md"]:
    shutil.copy2(root / "docs" / file, target / "docs" / file)

shutil.copy2(
    root / ".claude/hooks/check-luau.py",
    target / ".claude/hooks/check-luau.py"
)

config = {
    "project_id": slug,
    "name": name,
    "studio_sync_allowed": False,
    "roblox_place_id": None
}

(target / "project.json").write_text(
    json.dumps(config, indent=2)
)

with (target / "CLAUDE.md").open("a") as f:
    f.write(f"\n## Projet actif\n{name}\n")
    f.write("Consulter les fichiers dans memory/.\n")
    f.write("Verifier la place Roblox avant toute modification.\n")


# Configuration locale du nouveau projet
settings = {
    "permissions": {
        "defaultMode": "default",
        "deny": [
            "Read(./.env)",
            "Read(./.env.*)",
            "Bash(sudo *)",
            "Bash(git push --force *)"
        ]
    },
    "sandbox": {
        "enabled": True,
        "autoAllowBashIfSandboxed": False,
        "allowUnsandboxedCommands": False
    },
    "hooks": {
        "PostToolUse": [{
            "matcher": "Edit|Write",
            "hooks": [{
                "type": "command",
                "command": 'python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/check-luau.py"'
            }]
        }]
    }
}

(target / ".claude/settings.local.json").write_text(
    json.dumps(settings, indent=2) + "\n"
)


# Configuration automatique Rojo
for folder in ["src/server", "src/client", "src/shared", "build"]:
    (target / folder).mkdir(parents=True, exist_ok=True)

rojo = json.loads(
    (root / "templates/rojo/default.project.json").read_text()
)
rojo["name"] = name

(target / "default.project.json").write_text(
    json.dumps(rojo, indent=2) + "\n"
)


# Integration finale des outils du studio
(target / "scripts").mkdir(exist_ok=True)

for file in ["CHECKPOINTS.md", "TOKEN_OPTIMIZATION.md"]:
    shutil.copy2(root / "docs" / file, target / "docs" / file)

for file in ["auto-test.sh", "project-guard.py"]:
    shutil.copy2(root / "scripts" / file, target / "scripts" / file)

with (target / ".gitignore").open("a") as f:
    f.write("\nbuild/\n")

with (target / "CLAUDE.md").open("a") as f:
    f.write("\n## Verification du projet\n")
    f.write("Executer bash scripts/auto-test.sh avant validation.\n")
    f.write("Verifier project.json avant toute intervention.\n")
    f.write("Documenter les tests reels dans memory/TESTS.md.\n")

subprocess.run(["git", "init"], cwd=target, check=True)

print("Nouveau projet cree :", target)
print("Memoire et outils prepares.")
print("Synchronisation Roblox non activee.")
