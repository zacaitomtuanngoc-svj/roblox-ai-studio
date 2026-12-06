import json
import sys
import subprocess
from pathlib import Path

data = json.load(sys.stdin)
root = Path(__file__).resolve().parents[2]
file = data.get("tool_input", {}).get("file_path", "")

if not file:
    sys.exit(0)

path = (root / file).resolve()

if not path.is_relative_to(root):
    sys.exit(0)

if path.suffix not in (".lua", ".luau"):
    sys.exit(0)

if not path.is_file():
    sys.exit(0)

checks = [
    ("StyLua", ["/opt/homebrew/bin/stylua", "--syntax", "Luau", "--check", str(path)]),
    ("Selene", ["/opt/homebrew/bin/selene", str(path)])
]

failed = False

for name, command in checks:
    try:
        result = subprocess.run(
            command,
            cwd=root,
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode != 0:
            failed = True
            print(f"SENTINEL - {name}: verification necessaire", file=sys.stderr)
            print((result.stdout + result.stderr)[-3000:], file=sys.stderr)

    except (OSError, subprocess.TimeoutExpired) as error:
        failed = True
        print(f"{name}: {error}", file=sys.stderr)

sys.exit(2 if failed else 0)
