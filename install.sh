#!/usr/bin/env bash
# Checks the install. Needs no keys: each client's IDs are asked for at intake.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
target="$HOME/.claude/skills/optin-funnel-launch"

case "$(uname -s)" in
  Darwin | Linux | MINGW* | MSYS*) ;;
  *) echo "Unsupported system: $(uname -s). Use macOS, Linux, WSL or Git Bash." >&2; exit 1 ;;
esac

command -v python3 >/dev/null || { echo "FAIL python3 not found. Install Python 3.8 or newer." >&2; exit 1; }
python3 -c 'import sys; sys.exit(sys.version_info < (3, 8))' || { echo "FAIL Python 3.8 or newer needed." >&2; exit 1; }
echo "PASS python3"

if command -v claude >/dev/null; then echo "PASS Claude Code"; else echo "WARN 'claude' not on PATH. Install Claude Code: https://claude.com/claude-code"; fi

if [ ! -d "$target" ] || [ "$(cd "$target" && pwd -P)" != "$here" ]; then
  echo "FAIL this folder is $here, but Claude Code looks in $target" >&2
  echo "     Clone the repo there. See README.md." >&2
  exit 1
fi
echo "PASS installed in $target"

mkdir -p "$here/local"
python3 "$here/scripts/qa_gates.py" demo >/dev/null && echo "PASS self-check"

if [ -f "$here/local/funding-copy-proven.md" ]; then echo "PASS copy pack found"; else echo "INFO no copy pack. Claude writes copy from the structure instead."; fi
echo "Done. Open Claude Code and run: /optin-funnel-launch <client name>"
