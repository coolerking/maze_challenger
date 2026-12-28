# HuggingFace を使ったデータセット管理

## 1. ログイン

- Hugging Face サイトにアカウント作成、Access token を取得する



```shell
hf auth login
```

> 以下、Hugging Face ユーザIDを `tontontontonton` として記述します。
> ---
> `hf auth whoami` で現在のユーザIDを確認できます。

- Paste an Access token を選択
- Access token を入力してログイン完了

## 2. データセットリポジトリの作成


データセット用のリポジトリを非公開で作成します。
> 公開する場合は `--private` を外します。

```shell
hf repos create tontontontonton/maze_challenger --type dataset --private
```

以下、実行例:

```shell
$ hf repos create tontontontonton/maze_challenger --type dataset --private
✓ Repo created
  repo_id: tontontontonton/maze_challenger
  url: https://huggingface.co/datasets/tontontontonton/maze_challenger
$
```

### 3. データセットのアップロード

データセット(`data`、`meta`、`videos`)をアップロードします。
> 途中で切れた場合は、同じコマンドを再実行すると再開できます。

```shell
hf upload tontontontonton/maze_challenger \
  $HOME/projects/maze_challenger/datasets/iraira-test . \
  --type dataset
```

以下、実行例:
```shell
$ hf upload tontontontonton/maze_challenger \
  $HOME/projects/maze_challenger/datasets/iraira-test . \
  --type dataset
Found 247 files to upload
  Preparing   ████████████████████  247 / 247 ✓
  Uploading   ████████████████████  245 / 245 files  1.51GB · 0.00B/s ✓
  Validating  ████████████████████  100%
  Committing  ████████████████████  247 / 247 ✓
✓ Uploaded
  url: https://huggingface.co/datasets/tontontontonton/maze_challenger/commit/5b9cbfc84c94c5cc8321e76....
```

### 4. データセットのバージョンタグ付け

LeRobot が Hub から読み込む際に必要な、データセット形式のバージョンタグを付けます。

`meta/info.json` の `codebase_version` と同じ値を指定します。

```shell
hf repos tag create tontontontonton/maze_challenger v3.0 --type dataset
```

<p align="right">以上</p>
