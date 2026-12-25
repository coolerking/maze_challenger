# filename: teleop.sh
# テレオペレーション用スクリプト
# record で終了位置になっているロボットをもとに戻す

# カメラやロボットのデバイスパスを設定
WRIST=/dev/v4l/by-id/usb-Generic_USB_HD_Camera_200910120001-video-index0
TOP=/dev/v4l/by-id/usb-SunplusIT_Inc_Document_Camera_01.00.00-video-index0
FOLLOWER=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081359-if00
LEADER=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081377-if00

# num_read_retries: モーター通信の瞬断で落ちるのを防ぐ(1回50ms、既定は2)
lerobot-teleoperate \
    --display_ip=127.0.0.1 \
    --display_port=9876 \
    --robot.type=so101_follower \
    --robot.port="$FOLLOWER" \
    --robot.id=iraira_follower \
    --robot.num_read_retries=10 \
    --teleop.type=so101_leader \
    --teleop.port="$LEADER" \
    --teleop.id=iraira_leader \
    --teleop.num_read_retries=10 \
    --robot.cameras="{
        wrist: {
            type: opencv,
            index_or_path: '$WRIST',
            width: 640,
            height: 480,
            fps: 30
        },
        top: {
            type: opencv,
            index_or_path: '$TOP',
            width: 640,
            height: 480,
            fps: 30
        }
    }" \
    --display_data=true
