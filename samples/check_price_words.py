#!/usr/bin/env python3
"""ストアの文言（副題・プロモーション文など）に価格の言葉が入っていたら止める。

使い方: python3 check_price_words.py [文言を置いたフォルダ]
フォルダの下の *.txt を全部読む。標準ライブラリだけで動く。
問題なし=終了コード 0 / 見つかった=1
注: スクリーンショットの画像の中の文字は見られない。画像は目で見る。
"""
import pathlib
import re
import sys

# free の前後が英字でない時だけ拾う（\bfree\b は「freeで遊べる」のように日本語とくっつくと効かない）
NG = re.compile(
    r"無料|割引|セール|(?<![A-Za-z])free(?![A-Za-z])|discount|[¥￥]\s*\d|\d+\s*%\s*off",
    re.I,
)

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "metadata")
bad = []
for f in sorted(root.rglob("*.txt")):
    for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        if NG.search(line):
            bad.append(f"{f}:{n}: {line.strip()}")
if bad:
    print("NG: 価格の言葉があります")
    print(*bad, sep="\n")
    sys.exit(1)
print("OK:", root)
