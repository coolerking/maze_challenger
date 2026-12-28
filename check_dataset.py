#!/usr/bin/env python3
# filename: check_dataset.py
"""収集データセット(LeRobot v3.0形式)を全エピソードについてチェックする。

使い方: .venv/bin/python check_dataset.py [--only 2 3] [--root データセットのパス]
1項目でも NG があれば終了コード 1 を返す。各項目の説明は doc/check.md を参照。
"""
import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

JOINT_KEYS = {4: "observation.state", 5: "action"}
JOINT_DIM = 6


def read_parquets(directory):
    files = sorted(directory.glob("*/*.parquet"))
    if not files:
        sys.exit(f"parquet ファイルがありません: {directory}")
    return pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)


def decode_error(path):
    """動画を最後までデコードし、エラーがあればその内容を返す。"""
    r = subprocess.run(
        ["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-f", "null", "-"],
        capture_output=True, text=True, errors="replace",
    )
    if r.returncode or r.stderr.strip():
        return f"{path}: {r.stderr.strip() or f'終了コード {r.returncode}'}"
    return None


def main():
    p = argparse.ArgumentParser(description="収集データセットのチェック")
    p.add_argument("--root", type=Path,
                   default=Path(__file__).resolve().parent / "datasets/iraira-test")
    p.add_argument("--only", type=int, nargs="+", choices=range(1, 10),
                   default=list(range(1, 10)), metavar="No", help="実行する項目番号(1-9)")
    p.add_argument("--min-episodes", type=int, default=50, help="目標エピソード数")
    p.add_argument("--min-seconds", type=float, default=10.0, help="これより短いエピソードは NG")
    p.add_argument("--workers", type=int, default=8, help="動画デコードの並列数")
    args = p.parse_args()

    info = json.loads((args.root / "meta/info.json").read_text())
    fps = info["fps"]
    eps = read_parquets(args.root / "meta/episodes").set_index("episode_index").sort_index()
    data = read_parquets(args.root / "data").sort_values("index")
    by_ep = data.groupby("episode_index")
    video_keys = [k for k, f in info["features"].items() if f["dtype"] == "video"]
    failed = []

    def report(no, name, problems, summary):
        """problems が空なら OK。"""
        if problems:
            failed.append(no)
        print(f"[{'NG' if problems else 'OK'}] {no}. {name}: {summary}")
        for x in problems[:10]:
            print(f"       - {x}")
        if len(problems) > 10:
            print(f"       - ほか {len(problems) - 10} 件")

    def video_path(key, row):
        c = f"videos/{key}"
        return args.root / info["video_path"].format(
            video_key=key, chunk_index=int(row[f"{c}/chunk_index"]),
            file_index=int(row[f"{c}/file_index"]))

    if 1 in args.only:
        total = info["total_episodes"]
        bad = []
        if total < args.min_episodes:
            bad.append(f"目標 {args.min_episodes} 件に不足")
        if list(eps.index) != list(range(total)):
            bad.append("meta/episodes のエピソード番号に欠けまたは重複がある")
        if sorted(data["episode_index"].unique()) != list(range(total)):
            bad.append("data のエピソード番号が total_episodes と一致しない")
        report(1, "エピソード数", bad, f"{total} 件")

    if 2 in args.only:
        n = by_ep.size()
        bad = [f"エピソード {i}: メタデータ {length} / 実データ {n.get(i, 0)}"
               for i, length in eps["length"].items() if length != n.get(i, 0)]
        if info["total_frames"] != len(data):
            bad.append("合計フレーム数が一致しない")
        report(2, "フレーム数", bad, f"メタデータ {info['total_frames']} / 実データ {len(data)}")

    if 3 in args.only:
        sec = eps["length"] / fps
        bad = [f"エピソード {i}: {s:.1f} 秒" for i, s in sec.items() if s < args.min_seconds]
        report(3, "記録時間", bad, f"最短 {sec.min():.1f} 秒(エピソード {sec.idxmin()}) / "
                                  f"平均 {sec.mean():.1f} 秒 / 最長 {sec.max():.1f} 秒")

    for no, key in JOINT_KEYS.items():
        if no in args.only:
            dims = data[key].map(len)
            bad = [f"エピソード {i}: {JOINT_DIM} 要素でないフレームがある"
                   for i in data.loc[dims != JOINT_DIM, "episode_index"].unique()]
            report(no, "関節状態" if no == 4 else "関節指令", bad,
                   f"{key} の要素数 {sorted(dims.unique().tolist())}")

    if 6 in args.only:
        bad = []
        for key in JOINT_KEYS.values():
            ng = data[key].map(lambda v: not np.isfinite(v).all())
            bad += [f"{key} エピソード {i}: {c} フレーム"
                    for i, c in data[ng].groupby("episode_index").size().items()]
        report(6, "数値異常", bad, "NaN / Inf の検査")

    if 7 in args.only:
        dt = by_ep["timestamp"].diff().dropna()
        # 30fps なら約 0.0333 秒。1フレームの半分以上ずれたら飛び・逆転とみなす
        ng = dt[(dt - 1 / fps).abs() > 0.5 / fps]
        bad = [f"エピソード {data.at[i, 'episode_index']} フレーム {data.at[i, 'frame_index']}: "
               f"間隔 {v:.4f} 秒" for i, v in ng.items()]
        report(7, "タイムスタンプ", bad, f"間隔 {dt.min():.4f} - {dt.max():.4f} 秒")

    if 8 in args.only:
        files = sorted((args.root / "videos").rglob("*.mp4"))
        with ThreadPoolExecutor(args.workers) as ex:
            bad = [e for e in ex.map(decode_error, files) if e]
        if not files:
            bad = ["動画ファイルがない"]
        report(8, "動画", bad, f"{len(files)} 本をデコード")

    if 9 in args.only:
        bad = []
        if len(video_keys) != 2:
            bad.append(f"カメラが2台でない: {video_keys}")
        for key in video_keys:
            for i, row in eps.iterrows():
                path = video_path(key, row)
                if not path.is_file():
                    bad.append(f"エピソード {i}: {path} がない")
                span = row[f"videos/{key}/to_timestamp"] - row[f"videos/{key}/from_timestamp"]
                if abs(span * fps - row["length"]) > 0.5:
                    bad.append(f"エピソード {i}: {key} の動画区間とフレーム数が合わない")
        report(9, "動画の対応", bad, ", ".join(video_keys))

    print(f"\n結果: {'NG ' + str(failed) if failed else 'すべて OK'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
