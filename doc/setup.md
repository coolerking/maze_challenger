# Ubuntu PC セットアップ手順

## 前提条件

- Ubuntu 24.04 LTS 以降がインストールされていること
- NVIDIA GPU が搭載されていること(ドライバーが 580.65 以降であること)

```shell
sudo apt update
sudo apt upgrade -y
```

## シリアルポートアクセス権限
```shell
sudo usermod -aG dialout $USER
```

## video デバイスアクセス権限

```shell
sudo usermod -aG video $USER
```

## 再起動

```shell
sudo reboot
```

## GPU関連の確認

```shell
nvidia-smi
```

> NVIDIA ドライバーが 580.65 以降であることを確認


```shell
python -c "import torch; \
print('PyTorch:', torch.__version__); \
print('CUDA:', torch.version.cuda); \
print('CUDA available:', torch.cuda.is_available()); \
print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"
```

> `CUDA available: True` を確認する


## apt パッケージの更新・追加

```shell
sudo apt update
sudo apt install -y ffmpeg libevdev-dev v4l-utils git curl
```


## GitHub リポジトリのクローン

```shell
cd ~/projects
git clone https://github.com/coolerking/maze_challenger
```


## uv のインストール

```shell
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## uv の更新

```shell
uv self update
```

## venv 環境の構築

```shell
cd ~/projects/maze_challenger
#uv venv --python /usr/bin/python3
uv python install 3.12
uv venv --python 3.12
```

> 2026/12/22時点では、Python 3.14 だとキャリブレーション失敗するので、ドキュメントにある 3.12 を使用する

## venv環境の有効化

```shell
cd ~/projects/maze_challenger
source .venv/bin/activate
```

## LeRobot パッケージのインストール

|LeRobotオプション|用途|
|---|---|
|core_scripts|キャリブレーション・データ収集・再生|
|training|模倣学習・モデル学習|
|feetech|SO-101のサーボモーター対応|

```shell
uv pip install evdev
uv pip install 'lerobot[core_scripts,training,feetech]'
```

## ロボット・リーダデバイスの確認

以下のデバイスをUSB接続しておく

- SO-101 :AC接続する
- SO-101 カメラ
- SO-101 リーダ :AC接続する
- サンワサプライ SANWA SUPPLY USB書画カメラ CMS-V46W

> **注意**
> ---
> 再起動やUSBさしなおしでデバイスファイルの番号が変わることがあるので注意すること

### カメラデバイス

```shell
lerobot-find-cameras
```

実行例：

```shell
INFO 2026-12-22 10:22:21 _cameras.py:248 Saving images to outputs/captured_images
INFO 2026-12-22 10:22:21 d_cameras.py:55 Searching for OpenCV cameras...
INFO 2026-12-22 10:22:22 d_cameras.py:60 Found 4 OpenCV cameras.
INFO 2026-12-22 10:22:22 d_cameras.py:75 Searching for RealSense cameras...
ERROR 2026-12-22 10:22:22 d_cameras.py:84 Error finding RealSense cameras: 'NoneType' object has no attribute 'context'

--- Detected Cameras ---
Camera #0:
  Name: OpenCV Camera @ /dev/video0
  Type: OpenCV
  Id: /dev/video0
  Backend api: V4L2
  Default stream profile:
    Format: 0.0
    Fourcc: YUYV
    Width: 640
    Height: 480
    Fps: 30.0
--------------------
Camera #1:
  Name: OpenCV Camera @ /dev/video2
  Type: OpenCV
  Id: /dev/video2
  Backend api: V4L2
  Default stream profile:
    Format: 0.0
    Fourcc: YUYV
    Width: 640
    Height: 480
    Fps: 30.0
--------------------
Camera #2:
  Name: OpenCV Camera @ /dev/video4
  Type: OpenCV
  Id: /dev/video4
  Backend api: V4L2
  Default stream profile:
    Format: 0.0
    Fourcc: YUYV
    Width: 640
    Height: 480
    Fps: 30.0
--------------------
Camera #3:
  Name: OpenCV Camera @ /dev/video6
  Type: OpenCV
  Id: /dev/video6
  Backend api: V4L2
  Default stream profile:
    Format: 0.0
    Fourcc: GREY
    Width: 640
    Height: 360
    Fps: 15.0
--------------------
INFO 2026-12-22 10:22:22 _cameras.py:255 Starting image capture for 2.0 seconds from 4 cameras.
INFO 2026-12-22 10:22:22 _cameras.py:160 Preparing OpenCV ID /dev/video0 with default profile
INFO 2026-12-22 10:22:22 _cameras.py:185 Connecting to OpenCV camera: /dev/video0...
INFO 2026-12-22 10:22:24 a_opencv.py:197 OpenCVCamera(/dev/video0) connected.
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:24 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:25 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:26 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:26 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:26 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video0.png
INFO 2026-12-22 10:22:26 _cameras.py:222 Disconnecting camera with ID /dev/video0...
INFO 2026-12-22 10:22:26 a_opencv.py:636 OpenCVCamera(/dev/video0) disconnected.
INFO 2026-12-22 10:22:26 _cameras.py:160 Preparing OpenCV ID /dev/video2 with default profile
INFO 2026-12-22 10:22:26 _cameras.py:185 Connecting to OpenCV camera: /dev/video2...
INFO 2026-12-22 10:22:27 a_opencv.py:197 OpenCVCamera(/dev/video2) connected.
INFO 2026-12-22 10:22:27 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:27 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:27 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:27 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:27 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:27 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:27 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:28 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:29 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:29 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:29 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:29 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:29 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:29 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video2.png
INFO 2026-12-22 10:22:29 _cameras.py:222 Disconnecting camera with ID /dev/video2...
INFO 2026-12-22 10:22:29 a_opencv.py:636 OpenCVCamera(/dev/video2) disconnected.
INFO 2026-12-22 10:22:29 _cameras.py:160 Preparing OpenCV ID /dev/video4 with default profile
INFO 2026-12-22 10:22:29 _cameras.py:185 Connecting to OpenCV camera: /dev/video4...
INFO 2026-12-22 10:22:30 a_opencv.py:197 OpenCVCamera(/dev/video4) connected.
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:31 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:32 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:33 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video4.png
INFO 2026-12-22 10:22:33 _cameras.py:222 Disconnecting camera with ID /dev/video4...
INFO 2026-12-22 10:22:33 a_opencv.py:636 OpenCVCamera(/dev/video4) disconnected.
INFO 2026-12-22 10:22:33 _cameras.py:160 Preparing OpenCV ID /dev/video6 with default profile
INFO 2026-12-22 10:22:33 _cameras.py:185 Connecting to OpenCV camera: /dev/video6...
INFO 2026-12-22 10:22:34 a_opencv.py:197 OpenCVCamera(/dev/video6) connected.
INFO 2026-12-22 10:22:34 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:34 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:34 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:34 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:34 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:35 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:149 Saved image: outputs/captured_images/opencv__dev_video6.png
INFO 2026-12-22 10:22:36 _cameras.py:222 Disconnecting camera with ID /dev/video6...
INFO 2026-12-22 10:22:36 a_opencv.py:636 OpenCVCamera(/dev/video6) disconnected.
Image capture finished. Images saved to outputs/captured_images
(maze_challenger) hori@heavensdoor:~/projects/maze_challenger$
```

> outputs 上の画像を確認し、どのデバイスがどのカメラかを確認する。

以下のコマンドで使用デバイスファイルを検出できる。

```shell
v4l2-ctl --list-devices
```

実行例：

```shell
Document Camera: Document Camer (usb-0000:00:14.0-2.1):
	/dev/video0
	/dev/video1
	/dev/media0

USB HD Camera: USB HD Camera (usb-0000:00:14.0-2.2):
	/dev/video2
	/dev/video3
	/dev/media1

Integrated_Webcam_HD: Integrate (usb-0000:00:14.0-7):
	/dev/video4
	/dev/video5
	/dev/video6
	/dev/video7
	/dev/media2
	/dev/media
```

### ロボット・リーダ

```shell
lerobot-find-port
```

実行すると、以下の状態でとまる。

```shell
Finding all available ports for the MotorsBus.
Ports before disconnecting: ['/dev/ttyACM1', '/dev/ttyACM0', '/dev/ttyprintk', '/dev/ttyS31', '/dev/ttyS30', '/dev/ttyS29', '/dev/ttyS28', '/dev/ttyS27', '/dev/ttyS26', '/dev/ttyS25', '/dev/ttyS24', '/dev/ttyS23', '/dev/ttyS22', '/dev/ttyS21', '/dev/ttyS20', '/dev/ttyS19', '/dev/ttyS18', '/dev/ttyS17', '/dev/ttyS16', '/dev/ttyS15', '/dev/ttyS14', '/dev/ttyS13', '/dev/ttyS12', '/dev/ttyS11', '/dev/ttyS10', '/dev/ttyS9', '/dev/ttyS8', '/dev/ttyS7', '/dev/ttyS6', '/dev/ttyS5', '/dev/ttyS4', '/dev/ttyS3', '/dev/ttyS2', '/dev/ttyS1', '/dev/ttyS0', '/dev/tty63', '/dev/tty62', '/dev/tty61', '/dev/tty60', '/dev/tty59', '/dev/tty58', '/dev/tty57', '/dev/tty56', '/dev/tty55', '/dev/tty54', '/dev/tty53', '/dev/tty52', '/dev/tty51', '/dev/tty50', '/dev/tty49', '/dev/tty48', '/dev/tty47', '/dev/tty46', '/dev/tty45', '/dev/tty44', '/dev/tty43', '/dev/tty42', '/dev/tty41', '/dev/tty40', '/dev/tty39', '/dev/tty38', '/dev/tty37', '/dev/tty36', '/dev/tty35', '/dev/tty34', '/dev/tty33', '/dev/tty32', '/dev/tty31', '/dev/tty30', '/dev/tty29', '/dev/tty28', '/dev/tty27', '/dev/tty26', '/dev/tty25', '/dev/tty24', '/dev/tty23', '/dev/tty22', '/dev/tty21', '/dev/tty20', '/dev/tty19', '/dev/tty18', '/dev/tty17', '/dev/tty16', '/dev/tty15', '/dev/tty14', '/dev/tty13', '/dev/tty12', '/dev/tty11', '/dev/tty10', '/dev/tty9', '/dev/tty8', '/dev/tty7', '/dev/tty6', '/dev/tty5', '/dev/tty4', '/dev/tty3', '/dev/tty2', '/dev/tty1', '/dev/tty0', '/dev/tty']
Remove the USB cable from your MotorsBus and press Enter when done.
```

SO-101のコントローラ根元のUSB-CコネクタをはずしてEnter押下する。

以下実行例：

```shell
The port of this MotorsBus is '/dev/ttyACM0'
Reconnect the USB cable.
```
> この例では /dev/ttyACM0 が SO-101本体(フォロワー)

USB-Cを再接続する。

```shell
lerobot-find-port
```

以下の状態で止まる：

```shell
Finding all available ports for the MotorsBus.
Ports before disconnecting: ['/dev/ttyACM1', '/dev/ttyACM0', '/dev/ttyprintk', '/dev/ttyS31', '/dev/ttyS30', '/dev/ttyS29', '/dev/ttyS28', '/dev/ttyS27', '/dev/ttyS26', '/dev/ttyS25', '/dev/ttyS24', '/dev/ttyS23', '/dev/ttyS22', '/dev/ttyS21', '/dev/ttyS20', '/dev/ttyS19', '/dev/ttyS18', '/dev/ttyS17', '/dev/ttyS16', '/dev/ttyS15', '/dev/ttyS14', '/dev/ttyS13', '/dev/ttyS12', '/dev/ttyS11', '/dev/ttyS10', '/dev/ttyS9', '/dev/ttyS8', '/dev/ttyS7', '/dev/ttyS6', '/dev/ttyS5', '/dev/ttyS4', '/dev/ttyS3', '/dev/ttyS2', '/dev/ttyS1', '/dev/ttyS0', '/dev/tty63', '/dev/tty62', '/dev/tty61', '/dev/tty60', '/dev/tty59', '/dev/tty58', '/dev/tty57', '/dev/tty56', '/dev/tty55', '/dev/tty54', '/dev/tty53', '/dev/tty52', '/dev/tty51', '/dev/tty50', '/dev/tty49', '/dev/tty48', '/dev/tty47', '/dev/tty46', '/dev/tty45', '/dev/tty44', '/dev/tty43', '/dev/tty42', '/dev/tty41', '/dev/tty40', '/dev/tty39', '/dev/tty38', '/dev/tty37', '/dev/tty36', '/dev/tty35', '/dev/tty34', '/dev/tty33', '/dev/tty32', '/dev/tty31', '/dev/tty30', '/dev/tty29', '/dev/tty28', '/dev/tty27', '/dev/tty26', '/dev/tty25', '/dev/tty24', '/dev/tty23', '/dev/tty22', '/dev/tty21', '/dev/tty20', '/dev/tty19', '/dev/tty18', '/dev/tty17', '/dev/tty16', '/dev/tty15', '/dev/tty14', '/dev/tty13', '/dev/tty12', '/dev/tty11', '/dev/tty10', '/dev/tty9', '/dev/tty8', '/dev/tty7', '/dev/tty6', '/dev/tty5', '/dev/tty4', '/dev/tty3', '/dev/tty2', '/dev/tty1', '/dev/tty0', '/dev/tty']
Remove the USB cable from your MotorsBus and press Enter when done.
```

今度はSO-101 リーダデバイス側のコントローラ根元のUSB-CコネクタをはずしてEnter押下する。

以下実行例：

```shell
The port of this MotorsBus is '/dev/ttyACM1'
Reconnect the USB cable.
```
> この例では /dev/ttyACM1 が SO-101リーダ

### 論理デバイス名の決定

|デバイス	| デバイスファイル	|論理名|
|---|---|---|
|リーダー（黒）	|/dev/ttyACM1	|iraira_leader|
|フォロワー（白）	|/dev/ttyACM0	|iraira_follower|
|フォロワーカメラ	|/dev/video2	|wrist|
|書画カメラ CMS-V46W	|/dev/video0	|top|

## リーダのキャリブレーション

まず [この動画](https://www.youtube.com/watch?v=22n6f5xH9Dk) を見て、これからどのような操作を行ってキャリブレーションをおこなうのかを把握する。

動画での確認が終わったらリーダを準備する（電源ON、USB接続済）

```shell
lerobot-calibrate \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM1 \
    --teleop.id=iraira_leader
```

> シリアルアクセス権限がないと、ここでエラーになります。

```shell
INFO 2026-12-22 14:06:02 calibrate.py:98 {'robot': None,
 'teleop': {'calibration_dir': None,
            'id': 'iraira_leader',
            'num_read_retries': 2,
            'port': '/dev/ttyACM1',
            'use_degrees': True}}
INFO 2026-12-22 14:06:03 so_leader.py:99 iraira_leader SOLeader connected.
INFO 2026-12-22 14:06:03 operator.py:190
Running calibration of iraira_leader SOLeader

       ╭─────┬────────────────────┬──────╮ ◉╲═════╗   ← moveable claw
       │     │      forearm       │  ▤▤  │╤══╲════╝
       ╰┬───┬┴────────────────────┴──────┴┴═══════╝
        │   │                                  ███
        │   │                                  ███  ← handle
        │   │                                  ███
        │   │   upper arm
        │   │
        │   │
        │   │
   ╭────┴───┴────╮
   │   base ◉    │
   ╰──┬───────┬──╯
  ╭───┴───────┴───╮
  │▓▓▓ C-clamp ▓▓▓│
  ╰───────────────╯
 ═══════════════════════════════════════════════════
                table edge

Video walkthrough: https://huggingface.co/docs/lerobot/main/en/so101#calibration-video
Move the joints to the middle of their range of motion and press ENTER....
```

図にあるような中間位置にリーダの関節を代替の位置でいいのであわせてからEnterを押下する。

各関節を１つづつ両限界まで動かしきることを続け、リーダのグリッパー含めすべての関節を動かしてから Enterを押す。

```shell
Move ['shoulder_pan', 'shoulder_lift', 'elbow_flex', 'wrist_flex', 'gripper'] sequentially through their entire ranges of motion.
Recording positions. Press ENTER to stop...

-------------------------------------------
-------------------------------------------
NAME            |    MIN |    POS |    MAX
shoulder_pan    |    732 |   1982 |   3374
shoulder_lift   |    845 |   3233 |   3235
elbow_flex      |    818 |    829 |   3023
wrist_flex      |    867 |    882 |   3211
gripper         |   2033 |   2046 |   3283
Calibration saved to /home/hori/.cache/huggingface/lerobot/calibration/teleoperators/so_leader/iraira_leader.json
INFO 2026-12-22 14:07:09 o_leader.py:148 iraira_leader SOLeader disconnected.
```

リーダのキャリブレーションデータは `~/.cache/huggingface/lerobot/calibration/teleoperators/so_leader/iraira_leader.json` に格納される。

> 関節を動かしてもPOSの数値が変わらない場合は、デバイスファイルパスが誤っている可能性があります。

## フォロワーのキャリブレーション

フォロワーもほぼ同じ作業を繰り返す。
ただしフォロワーにはエンドエフェクタがグリップになっているので、この部分だけグリップの操作になる。


まず、フォロワーを準備する（電源ON、USB接続済）

```shell
lerobot-calibrate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM0 \
    --robot.id=iraira_follower
```

> シリアルアクセス権限がないと、ここでエラーになります。


```shell
INFO 2026-12-22 14:13:28 calibrate.py:98 {'robot': {'calibration_dir': None,
           'cameras': {},
           'disable_torque_on_disconnect': True,
           'id': 'iraira_follower',
           'max_relative_target': None,
           'num_read_retries': 2,
           'port': '/dev/ttyACM0',
           'position_d_coefficient': 32,
           'position_i_coefficient': 0,
           'position_p_coefficient': 16,
           'use_degrees': True},
 'teleop': None}
INFO 2026-12-22 14:13:28 follower.py:132 iraira_follower SOFollower connected.
INFO 2026-12-22 14:13:28 ts/robot.py:203
Running calibration of iraira_follower SOFollower

       ╭─────┬────────────────────┬──────╮ ◉╲═════╗   ← moveable claw
       │     │      forearm       │  ▤▤  │╤══╲════╝   ← fixed claw
       ╰┬───┬┴────────────────────┴──────┴┴═══════╝
        │   │
        │   │
        │   │
        │   │   upper arm
        │   │
        │   │
        │   │
   ╭────┴───┴────╮
   │   base ◉    │
   ╰──┬───────┬──╯
  ╭───┴───────┴───╮
  │▓▓▓ C-clamp ▓▓▓│
  ╰───────────────╯
 ═══════════════════════════════════════════════════
                table edge

Video walkthrough: https://huggingface.co/docs/lerobot/main/en/so101#calibration-video
Move the joints to the middle of their range of motion and press ENTER....
```

図にあるような中間位置にフォロワーの関節を代替の位置でいいのであわせてからEnterを押下する。

各関節を１つづつ両限界まで動かしきることを続け、フォロワーのグリッパー含めすべての関節を動かしてから Enterを押す。

```shell
Move ['shoulder_pan', 'shoulder_lift', 'elbow_flex', 'wrist_flex', 'gripper'] sequentially through their entire ranges of motion.
Recording positions. Press ENTER to stop...

-------------------------------------------
-------------------------------------------
NAME            |    MIN |    POS |    MAX
shoulder_pan    |    769 |   2099 |   3285
shoulder_lift   |    778 |   2012 |   3158
elbow_flex      |   1038 |   2193 |   3238
wrist_flex      |    754 |   2005 |   3112
gripper         |   2029 |   2040 |   3520
Calibration saved to /home/hori/.cache/huggingface/lerobot/calibration/robots/so_follower/iraira_follower.json
INFO 2026-12-22 14:14:52 follower.py:225 iraira_follower SOFollower disconnected.
```

> 関節を動かしてもPOSの数値が変わらない場合は、デバイスファイルパスが誤っている可能性があります。

フォロワーのキャリブレーションデータは、`~/.cache/huggingface/lerobot/calibration/robots/so_follower/iraira_follower.json` に格納される。


## テレオペレーションの実行

### カメラなし

```shell
lerobot-teleoperate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM0 \
    --robot.id=iraira_follower \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM1 \
    --teleop.id=iraira_leader
```

### カメラあり(2台)

```shell
lerobot-teleoperate \
    --robot.type=so101_follower \
    --robot.port=/dev/ttyACM0 \
    --robot.id=iraira_follower \
    --teleop.type=so101_leader \
    --teleop.port=/dev/ttyACM1 \
    --teleop.id=iraira_leader \
    --robot.cameras="{
        wrist: {
            type: opencv,
            index_or_path: '/dev/video2',
            width: 640,
            height: 480,
            fps: 30
        },
        top: {
            type: opencv,
            index_or_path: '/dev/video0',
            width: 640,
            height: 480,
            fps: 30
        }
    }" \
    --display_data=true
```

<p align="right">
Next Step &raquo;
</p>