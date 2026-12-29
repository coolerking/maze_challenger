# ACT のトレーニング

## 1. 前提

ACT のトレーニングを行う前に、以下の前提条件を満たしている必要があります。

|項目|内容|
|---|---|
|データセット|`iraira-test` が収録済みであること|
|チェック|`check_dataset.py` によるチェックが完了していること|
|環境|必要な Python 環境が構築済みであること|

### 1.1 Trackio の準備

```shell
uv pip install trackio```

### 1.2 W&B の準備

- [W&B](https://forge.coreweave.com/wandb/home) のアカウントを作成し、W&B の API キーを取得しておくこと。
    - W&B の API キーを環境変数 `WANDB_API_KEY` に設定しておくこと。
- W&Bサイトにて `maze_challenger` プロジェクトを作成しておくこと。

```shell
uv pip install wandb
wandb login
```

実行例:
```shell
$ uv pip install wandb
Resolved 29 packages in 189ms
Prepared 1 package in 322ms
Installed 17 packages in 10ms
 + annotated-types==0.9.0
 + cwevals==0.0.1b3
 + distro==1.9.0
 + httpcore==1.0.9
 + httpx==0.29.0
 + opentelemetry-api==1.46.2
 + opentelemetry-exporter-otlp-proto-common==1.46.2
 + opentelemetry-proto==1.46.2
 + opentelemetry-sdk==1.46.2
 + opentelemetry-semantic-conventions==0.67b2
 + platformdirs==4.16.0
 + protobuf==7.37.1
 + pydantic==2.14.4
 + pydantic-core==2.50.5
 + sniffio==1.3.1
 + typing-inspection==0.4.5
 + wandb==0.32.0

$ wandb login
2026/12/28 15:06:04 ERROR main: failed to get logger path error="error creating log directory: mkdir /home/hogehoge/.cache/wandb: file exists"
2026/12/28 15:06:04 INFO server: accepting connections addr=/tmp/wandb-887263-887300-626660255/socket
2026/12/28 15:06:04 INFO server: will exit if parent process dies ppid=887263
2026/12/28 15:06:04 INFO connection: ManageConnectionData: new connection created id=1(@)
wandb: [wandb.login()] Loaded credentials for https://api.forge.coreweave.com from WANDB_API_KEY.
wandb: Currently logged in as: tontonton (tontonton-personal) to https://api.forge.coreweave.com. Use `wandb login --relogin` to force relogin
2026/12/28 15:06:04 INFO handleInformTeardown: server teardown initiated id=1(@)
2026/12/28 15:06:04 INFO handleInformTeardown: server shutdown complete id=1(@)
2026/12/28 15:06:04 INFO server: is shutting down
2026/12/28 15:06:04 INFO connection: closing id=1(@)
2026/12/28 15:06:04 INFO connection: closed successfully id=1(@)
2026/12/28 15:06:04 INFO processOutgoingData: finished id=1(@)
2026/12/28 15:06:04 INFO server: listener closed addr=/tmp/wandb-887263-887300-626660255/socket
2026/12/28 15:06:06 INFO connection: ManageConnectionData: connection closed id=1(@)
2026/12/28 15:06:06 INFO server: all connections closed
(maze_challenger) hori@heavensdoor:~/projects/maze_challenger$
```


## 2. トレーニング環境の確認

```shell
source .venv/bin/activate
uv pip show lerobot
nvidia-smi
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"
hf auth whoami
lerobot-train --help | grep -E 'wandb|trackio'
```

以下、実行例:
```shell
$ uv pip show lerobot
Using Python 3.12.13 environment at: /home/hori/projects/maze_challenger/.venv
Name: lerobot
Version: 0.7.1
Location: /home/hori/projects/maze_challenger/.venv/lib/python3.12/site-packages
Requires: cmake, draccus, einops, filelock, fsspec, gymnasium, huggingface-hub, numpy, opencv-python-headless, packaging, pillow, requests, safetensors, setuptools, termcolor, torch, torchvision, tqdm
Required-by:
Mon Dec 28 14:54:02 2026

$ nvidia-smi
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 595.112.07             Driver Version: 595.112.07     CUDA Version: 13.2     |
+-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA GeForce RTX 3080 ...    Off |   00000000:01:00.0 Off |                  N/A |
| N/A   41C    P8             15W /  150W |      28MiB /  16384MiB |      0%      Default |
|                                         |                        |                  N/A |
+-----------------------------------------+------------------------+----------------------+

+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
|    0   N/A  N/A           51358      G   ...c/gnome-remote-desktop-daemon          3MiB |
|    0   N/A  N/A           51419      G   /usr/bin/gnome-shell                      3MiB |
+-----------------------------------------------------------------------------------------+



$ python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0))"

2.15.0+cu132
True
NVIDIA GeForce RTX 3080 Laptop GPU

$ hf auth whoami
✓ Logged in
  user: tontontontonton

$ lerobot-train --help | grep -E 'wandb|trackio'
                     [--ema.type {warmup,constant,power}] [--trackio str]
                     [--trackio.enable bool] [--trackio.disable_artifact bool]
                     [--trackio.project str] [--trackio.space_id [str]]
                     [--trackio.push_to_hub bool] [--trackio.private [bool]]
                     [--trackio.run_name [str]] [--trackio.resume [str]]
                     [--trackio.capture_console bool] [--peft str]
  --trackio str         Config file for trackio (default: None)
TrackioConfig ['trackio']:
  Training run tracking with Trackio (https://huggingface.co/docs/trackio).
      On by default. Runs go to a Hugging Face Space (see `space_id`), or stay local (`trackio show`) with
  --trackio.enable bool
  --trackio.disable_artifact bool
  --trackio.project str
  --trackio.space_id [str]
                        else the private `<user>/lerobot-trackio` when logged
  --trackio.push_to_hub bool
  --trackio.private [bool]
                        automatically selected <user>/lerobot-trackio Space.
  --trackio.run_name [str]
  --trackio.resume [str]
  --trackio.capture_console bool
```

## 3. トレーニングの実行

### 3.1 Trackio 使用時

```shell
lerobot-train \
  --dataset.repo_id=tontontontonton/maze_challenger \
  --policy.type=act \
  --policy.device=cuda \
  --policy.push_to_hub=false \
  --output_dir=outputs/train/act_l1_baseline_v01 \
  --job_name=act_l1_baseline_v01 \
  --batch_size=8 \
  --steps=20000 \
  --num_workers=4 \
  --seed=42 \
  --save_checkpoint=true \
  --save_freq=5000 \
  --log_freq=100 \
  --trackio.enable=true \
  --trackio.project=maze_challenger \
  --trackio.disable_artifact=true
```

実行後、監視は、Trackioダッシュボードを起動して参照してください。

```shell
trackio show --project maze_challenger --host 0.0.0.0 
```

`http://<IPアドレス>:7860` にアクセスして Trackio ダッシュボードを参照してください。

![Trackio ダッシュボード実行例](./assets/trackio_sample.png)

### 3.2 W&B 使用時

```shell
lerobot-train \
  --dataset.repo_id=tontontontonton/maze_challenger \
  --policy.type=act \
  --policy.device=cuda \
  --policy.push_to_hub=false \
  --output_dir=outputs/train/act_l1_baseline_v01 \
  --job_name=act_l1_baseline_v01 \
  --batch_size=8 \
  --steps=20000 \
  --num_workers=4 \
  --seed=42 \
  --save_checkpoint=true \
  --save_freq=5000 \
  --log_freq=100 \
  --wandb.enable=true \
  --wandb.project=maze_challenger \
  --wandb.disable_artifact=true # W&B 上にモデルのアーティファクトをアップロードしない
```

監視は　W&Bサイトを参照してください。

## 4. トレーニング結果の確認

学習済みモデルは [outputs/](../outputs/)、ログは `~/.cache/huggingface/trackio/` に出力されています。

### 4.1 学習済みモデル

- パス: `~/projects/maze_challenger/outputs/train/act_l1_baseline_v01/checkpoints/`

```text
checkpoints/
├── 005000/
├── 010000/
├── 015000/
├── 020000/                       ← 最終ステップ
│   ├── pretrained_model/         ← 推論に使うのはここ
│   │   ├── model.safetensors     … モデルの重み（約207MB）
│   │   ├── config.json           … ACTモデルの設定
│   │   ├── train_config.json     … 学習時の全設定
│   │   └── policy_preprocessor / policy_postprocessor 関連
│   │                             … 入出力の前処理・後処理（正規化など）
│   └── training_state/           ← 学習の再開用
│       ├── optimizer_state.safetensors（約413MB）
│       └── training_step.json、rng_state.safetensors など
└── last -> 020000                … 最新へのシンボリックリンク
```

チェックポイントは1つ約620MB、4つで約2.5GBです。
推論だけなら `training_state/` は不要です。

### 4.2 ログデータ

- パス: `~/.cache/huggingface/trackio/`


- `maze_challenger.db`: lossなどのメトリクスと、GPU・CPUの使用状況が入ったSQLiteファイルです（約2MB）。trackio show --project maze_challenger はこの内容を表示します。
- `media/`: 画像や動画などのメディア用ディレクトリです。

> **注意点**
> --
> - 端末の表示はファイルに残っていません。 
>     - 残したい場合は、コマンドの末尾に `2>&1 | tee train.log` を付けてください。
> - ログは `~/.cache` の中にあります。 
>     - キャッシュを掃除すると一緒に消えるおそれがあるので、残したい場合は `maze_challenger.db` をあらかじめバックアップしてください。
> - `outputs/` はGitの管理対象外です。
>     - `git status` に出てこないため、モデルはコミットしても保存されません。必要なら別途バックアップするか、Hugging Face Hubにアップロードしてください。

### 4.3 トレーニング実行

#### 4.3.1 初回

```shell
lerobot-train \
  --dataset.repo_id=tontontontonton/maze_challenger \
  --policy.type=act \
  --policy.device=cuda \
  --policy.push_to_hub=false \
  --output_dir=outputs/train/act_l1_baseline_v01 \
  --job_name=act_l1_baseline_v01 \
  --batch_size=8 \
  --steps=20000 \
  --num_workers=4 \
  --seed=42 \
  --save_checkpoint=true \
  --save_freq=5000 \
  --log_freq=100 \
  --trackio.enable=true \
  --trackio.project=maze_challenger \
  --trackio.disable_artifact=true
```

- 実行日: 2026年12月29日(JST)
    - 開始時刻: 7時45分
    - 終了時刻: 9時8分
    - 所要時間: 約1時間23分

- 実行時間内訳

│                  区間                  │   開始   │   終了   │     時間      │
|----------------------------------------|----------|----------|---------------|
│ 準備（データセットのダウンロードなど） │ 07:45:29 │ 07:48:38 │ 3分9秒        │
│ 学習（20,000ステップ）                 │ 07:48:38 │ 09:08:13 │ 1時間19分35秒 │
│ 全体                                   │ 07:45:29 │ 09:08:13 │ 1時間22分44秒 │

- lossの推移

│ step  │  loss  │ l1_loss │ kld_loss │
|-------|--------|---------|----------|
│ 100   │ 10.428 │ 0.626   │ 0.980    │
│ 5000  │ 0.369  │ 0.179   │ 0.019    │
│ 10000 │ 0.183  │ 0.137   │ 0.005    │
│ 15000 │ 0.150  │ 0.128   │ 0.002    │
│ 20000 │ 0.119  │ 0.109   │ 0.001    │


> - `loss`: モデルの全体的な損失
> - `l1_loss`: L1 損失（平均絶対誤差）
> - `kld_loss`: Kullback-Leibler 発散に基づく損失

- 評価
    - 妥当な点
        - ACTの基本設定: 学習率1e-5、KL重み10、chunk_size 100は、どれもACTの標準的な値
        - 安定性: 損失は発散せずに下がった
        - 処理速度: データ読み込み待ちは1ステップ0.243秒のうち約0.003秒なので、num_workers=4 で足りている
    - 見直したい点（優先順）
        1. steps=20000 は少なめ
            - 65,611フレームに対して約2.4周しか学習していない
            - l1_lossは10,000で0.137、15,000で0.128、20,000で0.109と、まだ下がり続けている
            - 80,000〜100,000ステップが次の目安（今回の速度なら、10万ステップは合計約6.6時間、続きからなら約5.3時間となる）
        2. n_action_steps=100 は精密動作には長い
            - 30fpsでは約3.3秒間、カメラを見直さずに動き続ける設定なので、ずれを途中で修正できない
            - これは推論時の設定なので、再学習なしで変更可能
                - 10〜30に減らすか、temporal_ensemble_coeff=0.01 と n_action_steps=1 の組み合わせを試す
        3. 検証データがない（eval_split=0.0）
            - 次に最初から学習するときは、--dataset.eval_split=0.1 --eval_steps=1000 を付けるほうがいい
        4. 60秒の上限付近で終わるエピソードが5件ある（0, 1, 2, 3, 14）
            - ゴール前に打ち切られていないか、映像で確認すること
                - 途中で切れていれば --dataset.exclude_episodes で除外可能
    - その他
        - batch_size=8 は標準的な値
        - GPUメモリは16GB中約3.7GBしか使っていないので16にすることは可能だが、1ステップの時間も延びるため、優先度は低め

#### 4.3.2 2回目

```shell
lerobot-train \
  --dataset.repo_id=tontontontonton/maze_challenger \
  --dataset.exclude_episodes='[0,1,2,3,14]' \
  --dataset.eval_split=0.1 \
  --eval_steps=5000 \
  --policy.type=act \
  --policy.device=cuda \
  --policy.n_action_steps=20 \
  --policy.push_to_hub=false \
  --output_dir=outputs/train/act_l1_eval_v02 \
  --job_name=act_l1_eval_v02 \
  --batch_size=8 \
  --steps=100000 \
  --num_workers=4 \
  --seed=42 \
  --save_checkpoint=true \
  --save_freq=5000 \
  --log_freq=100 \
  --trackio.enable=true \
  --trackio.project=maze_challenger \
  --trackio.disable_artifact=true \
  --trackio.push_to_hub=false \
  2>&1 | tee train_act_l1_eval_v02.log
```

TBD

- 実行日: 2026年12月29日(JST)
    - 開始時刻: 10時30分
    - 終了時刻: 11時53分
    - 所要時間: 約1時間23分


<p align="right">以上</p>