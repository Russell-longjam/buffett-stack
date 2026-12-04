#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WB_HOME="${WB_HOME:-$HOME/.buffett}"

mkdir -p "$WB_HOME/bin" "$WB_HOME/data" "$WB_HOME/journal"
chmod 700 "$WB_HOME/journal" 2>/dev/null || true

if [ ! -d "$WB_HOME/archive/.git" ]; then
  echo "Cloning the archive into $WB_HOME/archive ..."
  git clone --depth 1 -q https://github.com/user-4401/warren-buffett-archive "$WB_HOME/archive"
else
  echo "Archive already present. Updating ..."
  git -C "$WB_HOME/archive" pull --ff-only -q || echo "Update skipped (local changes or offline)."
fi

python3 "$ROOT/scripts/build-index.py" --archive "$WB_HOME/archive" --out "$WB_HOME/data"

cp "$ROOT/data/concepts.json" "$ROOT/data/stories.json" "$ROOT/data/entities.json" "$WB_HOME/data/"

install -m 755 "$ROOT/scripts/wb-search" "$WB_HOME/bin/wb-search"
install -m 755 "$ROOT/scripts/wb-cite" "$WB_HOME/bin/wb-cite"
install -m 755 "$ROOT/scripts/wb-memory" "$WB_HOME/bin/wb-memory"
ln -sf "$WB_HOME/bin/wb-search" "$WB_HOME/bin/wb"
"$WB_HOME/bin/wb-memory" init

if [ -d "$HOME/.claude/skills" ] && [ ! -e "$HOME/.claude/skills/buffett" ]; then
  ln -s "$ROOT/skills/buffett" "$HOME/.claude/skills/buffett"
  echo "Installed skill symlink at ~/.claude/skills/buffett"
fi

echo "Ready. Try: ~/.buffett/bin/wb-search --concept margin-of-safety"
