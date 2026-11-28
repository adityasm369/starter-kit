#!/usr/bin/env bash
# Install the starter kit as a global agent skill for Claude Code, Codex, Gemini CLI and Antigravity.
#
# Usage:  tools/install-skill.sh [git-source]
#         default source: https://github.com/adityasm369/starter-kit.git
# Run it again at any time to update the installed copy.
#
# One shared copy lives in ~/.agents/skills, which Codex and Gemini CLI both read.
# Claude Code and Antigravity get a link to it. No links go in ~/.codex/skills or
# ~/.gemini/skills, because those tools also read ~/.agents/skills and would load the skill twice.
set -euo pipefail

NAME=project-starter-kit
SRC=${1:-https://github.com/adityasm369/starter-kit.git}
DEST="$HOME/.agents/skills/$NAME"

mkdir -p "$(dirname "$DEST")"
if [ -d "$DEST/.git" ]; then
  git -C "$DEST" pull --ff-only -q && echo "Updated $DEST"
elif [ -e "$DEST" ]; then
  echo "$DEST exists but is not a git clone. Move it aside and run this again." >&2; exit 1
else
  git clone -q "$SRC" "$DEST" && echo "Installed $DEST"
fi

link() {  # $1 = a tool's global skills folder
  mkdir -p "$1"; local l="$1/$NAME"
  if [ -L "$l" ] || [ ! -e "$l" ]; then ln -sfn "$DEST" "$l"; echo "Linked $l"
  else echo "Skipped $l: a real folder is already there." >&2; fi
}
link "$HOME/.claude/skills"          # Claude Code
link "$HOME/.gemini/config/skills"   # Antigravity (agy)
echo "Codex and Gemini CLI read $DEST directly."
