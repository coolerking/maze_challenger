# 収集データセットのチェック

## チェック項目

|No|チェック項目|確認内容|
|---|---|---|
|1|エピソード数|全件存在するか(目標：50エピソード以上)|
|2|フレーム数|メタデータと実データが一致するか|
|3|記録時間|極端に短いエピソードがないか|
|4|関節状態|6要素存在するか|
|5|関節指令|6要素存在するか|
|6|数値異常|NaN、Infなどが存在しないか|
|7|タイムスタンプ|大きな飛びや逆転がないか|
|8|動画|全ファイルが正常にデコードできるか|
|9|動画の対応|各エピソードが両カメラの動画を参照できるか|

## チェック方法

全項目をまとめて確認するには、リポジトリのルートで以下を実行します。

全エピソードを検査し、項目ごとに `OK` / `NG` を表示します。
1項目でも `NG` があれば終了コードは1になります。

```shell
cd $HOME/projects/maze_challenger
.venv/bin/python check_dataset.py
```

個別に確認する場合は、以下の各項目のコマンドを同じディレクトリで実行します。

### 1. エピソード数の確認

エピソード数が目標の50件以上存在するかを確認します。

`meta/info.json` の `total_episodes` が50件以上であること、エピソード番号に欠けや重複がないことを調べます。

```shell
.venv/bin/python check_dataset.py --only 1
```

### 2. フレーム数の確認

メタデータと実データのフレーム数が一致するかを確認します。

`meta/info.json` の `total_frames` と `data/` の総行数、および `meta/episodes/` の `length` とエピソードごとの行数を比較します。

```shell
.venv/bin/python check_dataset.py --only 2
```

### 3. 記録時間の確認

極端に短いエピソードがないかを確認します。

`meta/episodes/` の `length`(フレーム数)を fps で割って秒数を求めます。10秒未満を NG とします(`--min-seconds` で変更可能)。

```shell
.venv/bin/python check_dataset.py --only 3
```

### 4. 関節状態の確認

`data/` の `observation.state` が全フレームで6要素存在するかを確認します。

```shell
.venv/bin/python check_dataset.py --only 4
```

### 5. 関節指令の確認

`data/` の `action` が全フレームで6要素存在するかを確認します。

```shell
.venv/bin/python check_dataset.py --only 5
```

### 6. 数値異常の確認

`observation.state` および `action` に NaN や Inf が存在しないかを確認します。

```shell
.venv/bin/python check_dataset.py --only 6
```

### 7. タイムスタンプの確認

エピソードごとに `data/` の `timestamp` の間隔を調べ、大きな飛びや逆転がないかを確認します。

30fps では約0.0333秒間隔になります。1フレームの半分を超えてずれた箇所を NG とします。

```shell
.venv/bin/python check_dataset.py --only 7
```

### 8. 動画の確認

`videos/` 内の全動画ファイルを `ffmpeg` で最後までデコードし、エラーが出ないかを確認します。

```shell
.venv/bin/python check_dataset.py --only 8
```

### 9. 動画の対応の確認

各エピソードが両カメラ(`observation.images.wrist`、`observation.images.top`)の動画を参照できるかを確認します。

`meta/episodes/` が指す動画ファイルの有無と、動画区間の長さがフレーム数と合うかを調べます。

```shell
.venv/bin/python check_dataset.py --only 9
```

<p align="right">
<a href="./huggingface.md">Next Step &raquo;</a>
</p>
