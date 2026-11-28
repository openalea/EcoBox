#!/bin/bash
# Runs tutorial 1 from start to end (as ecobox's CI does): every cell of the notebook, its files in outputs/.
set -euo pipefail
cd "$(dirname "$0")"
python -m pytest --nbmake ecobox_alone.ipynb
