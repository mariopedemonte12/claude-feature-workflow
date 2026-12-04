#!/usr/bin/env bash
# Installs the /feature and /feature-kit skills as standalone Claude Code skills, with their two agents.
#   ./install.sh            -> ~/.claude/skills/{feature,feature-kit}   (all your projects)
#   ./install.sh --project  -> ./.claude/skills/{feature,feature-kit}   (current project only)
#   add --force to replace an existing installation
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$ROOT/skills"
DEST="$HOME/.claude/skills"
FORCE=0

for arg in "$@"; do
  case "$arg" in
    --project) DEST="$PWD/.claude/skills" ;;
    --force)   FORCE=1 ;;
    -h|--help) sed -n '2,5p' "$0"; exit 0 ;;
    *) echo "Unknown option: $arg" >&2; exit 2 ;;
  esac
done

for skill in feature feature-kit; do
  if [[ -e "$DEST/$skill" && $FORCE -ne 1 ]]; then
    echo "Already exists: $DEST/$skill (re-run with --force to replace it)" >&2
    exit 1
  fi
done
AGENTS="$(dirname "$DEST")/agents"
for agent in "$ROOT"/agents/*.md; do
  if [[ -e "$AGENTS/${agent##*/}" && $FORCE -ne 1 ]]; then
    echo "Already exists: $AGENTS/${agent##*/} (re-run with --force to replace it)" >&2
    exit 1
  fi
done

mkdir -p "$DEST" "$AGENTS"
for skill in feature feature-kit; do
  rm -rf "${DEST:?}/$skill"
  cp -R "$SRC/$skill" "$DEST/$skill"
  echo "Installed to $DEST/$skill"
done
for agent in "$ROOT"/agents/*.md; do
  cp --remove-destination "$agent" "$AGENTS/"
  echo "Installed to $AGENTS/${agent##*/}"
done
echo "Start a new Claude Code session and type: /feature <what you want to build>"
echo "  it recommends DIRECT, SDD or EVO and asks whether it orchestrates or executes"
echo "or, to work by hand with the workflow's skills on demand: /feature-kit"
