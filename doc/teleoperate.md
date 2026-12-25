# テレオペレーションを実行する

## リーダとフォロワーの電源を入れる

|機器種類|デバイスパス|ACアダプタ種類|
|リーダー（黒）  | `/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081377-if00`   | 5V4A |
|フォロワー（白）| `/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081359-if00`   | 12V2A |

## rerun-sdk のバージョン確認

Ubuntuへログイン。

```bash
cd ~/projects/maze_challenger
source .venv/bin/activate
uv show rerun-sdk
```

以下実行例：

```shell
Name: rerun-sdk
Version: 0.45.0
Location: /home/hori/projects/maze_challenger/.venv/lib/python3.12/site-packages
Requires: attrs, numpy, pillow, psutil, pyarrow, typing-extensions
Required-by:
(maze_challenger) hori@heavensdoor:~/projects/maze_challenger$
```

## rerun-sdk のインストール

Windows ターミナルを開く。

rerun-sdkの同じバージョンをインストールする。

```bash
pip install rerun-sdk==0.45.0
```

## rerun の起動

Windows ターミナルで以下を実行。

```shell
python -m rerun --port 9876
```

> Windows にGUIが表示される（Welcome画面）。

以下実行例：

```shell
2026-12-23T03:47:20.426913Z  INFO re_perf_telemetry::telemetry: Telemetry initialized enabled=false service=rerun trace_mode="off" traces=off logs=off metrics=off tracy=false
2026-12-23T03:47:20.431382Z  INFO re_grpc_server: Listening for gRPC connections on 0.0.0.0:9876. Connect by running `rerun --connect rerun+http://127.0.0.1:9876/proxy` gui_notification=false
2026-12-23T03:47:20.839369Z  WARN egui_wgpu::winit: A transparent surface was requested, but the active wgpu surface does not support a `CompositeAlphaMode` with transparency.
```

> このターミナルはそのままにしておく。

## ssh 接続

別のWindowsターミナルを開く。

以下のコマンドでUbuntuPCへSSH接続を行う。

```shell
ssh -R 9876:127.0.0.1:9876 hori@192.168.11.12
```

## tmux セッション開始

```shell
tmux new -s lerobot
```

## venv の有効化

```shell
cd ~/projects/maze_challenger
source .venv/bin/activate
```


## lerobot-tereoperate の疎通テスト

以下のコマンドで、リーダ操作に従ってフォロワーが動作することを確認する。

```bash
lerobot-teleoperate \
    --display_data=true \
    --display_ip=127.0.0.1 \
    --display_port=9876 \
    --robot.type=so101_follower \
    --robot.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081359-if00 \
    --robot.id=iraira_follower \
    --robot.num_read_retries=10 \
    --teleop.type=so101_leader \
    --teleop.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081377-if00 \
    --teleop.id=iraira_leader \
    --teleop.num_read_retries=10
```

Windows 上のrerun GUI上にリーダ(Action側のグラフ)とフォロワー(Observation側のグラフ)が表示される。
操作に合わせてグラフが追従変化していることも確認する。

Ctrl+C で停止する。

## lerobot-tereoperate のカメラ表示テスト

以下のコマンドで、リーダ操作に従ってフォロワーのカメラ映像が表示されることを確認する。

```shell
lerobot-teleoperate \
    --display_ip=127.0.0.1 \
    --display_port=9876 \
    --robot.type=so101_follower \
    --robot.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081359-if00 \
    --robot.id=iraira_follower \
    --robot.num_read_retries=10 \
    --teleop.type=so101_leader \
    --teleop.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_5B79081377-if00 \
    --teleop.id=iraira_leader \
    --teleop.num_read_retries=10 \
    --robot.cameras="{
        wrist: {
            type: opencv,
            index_or_path: '/dev/v4l/by-id/usb-Generic_USB_HD_Camera_200910120001-video-index0',
            width: 640,
            height: 480,
            fps: 30
        },
        top: {
            type: opencv,
            index_or_path: '/dev/v4l/by-id/usb-SunplusIT_Inc_Document_Camera_01.00.00-video-index0',
            width: 640,
            height: 480,
            fps: 30
        }
    }" \
    --display_data=true
```

![表示例](./assets/renew_sample.png)

## lerobot-teleoperate による初期位置への移動


```shell
lerobot-teleoperate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM0 \
    --robot.id=iraira_follower \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM1 \
    --teleop.id=iraira_leader
```

実行したらリーダを使って、フォロワーを初期位置に移動させる。
移動したらいったんCtrl+Cで停止。

## lerobot-record で1エピソード(60秒)を収集

データセットRepo IDを `coolerking/iraira-test` に設定し、このデータセットにエピソードを追加していく場合以下のコマンドを使用する。

初回の場合：
```shell
lerobot-record \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM0 \
    --robot.id=iraira_follower \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM1 \
    --teleop.id=iraira_leader \
    --robot.cameras="{
        wrist: {type: opencv, index_or_path: '/dev/video2', width: 640, height: 480, fps: 30},
        top: {type: opencv, index_or_path: '/dev/video0', width: 640, height: 480, fps: 30}
    }" \
    --dataset.repo_id=coolerking/iraira-test \
    --dataset.root="$HOME/projects/maze_challenger/datasets/iraira-test" \
    --dataset.num_episodes=1 \
    --dataset.episode_time_s=60 \
    --dataset.reset_time_s=0 \
    --dataset.single_task="Trace the curve" \
    --dataset.push_to_hub=false \
    --display_data=true
```

2回目以降の場合：
```shell
lerobot-record \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM0 \
    --robot.id=iraira_follower \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM1 \
    --teleop.id=iraira_leader \
    --robot.cameras="{
        wrist: {type: opencv, index_or_path: '/dev/video2', width: 640, height: 480, fps: 30},
        top: {type: opencv, index_or_path: '/dev/video0', width: 640, height: 480, fps: 30}
    }" \
    --dataset.repo_id=coolerking/iraira-test \
    --dataset.root="$HOME/projects/maze_challenger/datasets/iraira-test" \
    --dataset.num_episodes=1 \
    --dataset.episode_time_s=60 \
    --dataset.reset_time_s=0 \
    --dataset.single_task="Trace the curve" \
    --dataset.push_to_hub=false \
    --display_data=true \
    --resume=true
```

60秒で自動で収集修了するので、おわったら再度初期状態に戻して、必要エピソード数を収集する。

データセットは `$HOME/projects/maze_challenger/datasets/iraira-test` に保存される。

TBD

<p align="right">
以上
</p>