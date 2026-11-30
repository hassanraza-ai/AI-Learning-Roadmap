#!/usr/bin/env bash
# Run the campaign from any directory.
#
#   ./run.sh            same as: python3 scripts/game.py
#   ./run.sh status
#   ./run.sh next
#
# The script changes into its own directory first, so a shell opened in $HOME,
# or a path with spaces, cannot break it.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 not found on PATH. Install Python 3.10 or newer." >&2
  exit 1
fi

if ! python3 -c "import yaml" >/dev/null 2>&1; then
  echo "PyYAML is missing. Install it with: python3 -m pip install pyyaml" >&2
  exit 1
fi

exec python3 scripts/game.py "$@"
