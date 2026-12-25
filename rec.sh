#!/usr/bin/env bash
# filename: rec.sh
# 2回目以降の録画用スクリプト

# 2回目以降の録画(既存データセットに追記)
exec "$(dirname "$0")/rec_common.sh" --resume=true
