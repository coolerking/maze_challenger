#!/usr/bin/env bash
# filename: viz.sh
# 収録済みエピソードを rerun で表示する。使い方: ./viz.sh [エピソード番号(既定 0)]
source "$(dirname "$0")/.venv/bin/activate"
set -euo pipefail

DATASET="$HOME/projects/maze_challenger/datasets/iraira-test"
EPISODE="${1:-0}"

lerobot-dataset-viz \
    --repo-id coolerking/iraira-test \
    --root "$DATASET" \
    --mode local \
    --display-compressed-images \
    --episode-index "$EPISODE" \
    "${@:2}"
