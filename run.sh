#!/usr/bin/env bash
# Bash launcher: checks prerequisites, records host details, starts Python app.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"
if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: Python 3 is required." >&2
  exit 1
fi
echo "=== OS Resource Manager launcher ==="
echo "Host: $(hostname)"
echo "Date: $(date)"
echo "Python: $(python3 --version)"
echo "Platform: $(uname -srm)"
mkdir -p output
python3 -m os_simulator.app "$@"
