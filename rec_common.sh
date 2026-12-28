#!/usr/bin/env bash
# filename: rec_common.sh
# 共通設定や変数を定義するスクリプト

# rec_1st.sh / rec.sh の共通処理。直接実行せず、どちらかから呼び出す。
source "$(dirname "$0")/.venv/bin/activate"
set -euo pipefail

WRIST=/dev/v4l/by-id/usb-Generic_USB_HD_Camera_200910120001-video-index0
TOP=/dev/v4l/by-id/usb-SunplusIT_Inc_Document_Camera_01.00.00-video-index0
FOLLOWER=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081359-if00
LEADER=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081377-if00

# wrist カメラが暗所で約17fpsに落ちるのを防ぐ
v4l2-ctl -d "$WRIST" -c exposure_dynamic_framerate=0

# num_read_retries: モーター通信の瞬断で録画全体が落ちるのを防ぐ(1回50ms、既定は2)
# rerun に表示する場合は --display_data=true に変更する
lerobot-record \
    --robot.type=so101_follower \
    --robot.port="$FOLLOWER" \
    --robot.id=iraira_follower \
    --robot.num_read_retries=10 \
    --teleop.type=so101_leader \
    --teleop.port="$LEADER" \
    --teleop.id=iraira_leader \
    --teleop.num_read_retries=10 \
    --robot.cameras="{
        wrist: {type: opencv, index_or_path: '$WRIST', width: 640, height: 480, fps: 30, fourcc: MJPG},
        top: {type: opencv, index_or_path: '$TOP', width: 640, height: 480, fps: 30, fourcc: MJPG}
    }" \
    --dataset.repo_id=coolerking/iraira-test \
    --dataset.no_stamp=true \
    --dataset.root="$HOME/projects/maze_challenger/datasets/iraira-test" \
    --dataset.num_episodes=1 \
    --dataset.episode_time_s=60 \
    --dataset.reset_time_s=0 \
    --dataset.single_task="Trace the curve" \
    --dataset.push_to_hub=false \
    --display_data=false \
    "$@"
