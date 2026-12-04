#!/usr/bin/env python3
"""PrivacyInfo.xcprivacy が Xcode のプロジェクトの Copy Bundle Resources に入っているかを見る。

使い方: python3 check_privacy_in_project.py [project.pbxproj のパス]
標準ライブラリだけで動く。入っている=終了コード 0 / 入っていない=1 / ファイルが無い=2
注: いちばん確実なのは、ビルドした .app の中に PrivacyInfo.xcprivacy があるかを見ること。
    例: find build -name PrivacyInfo.xcprivacy
"""
import pathlib
import sys

path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "ios/Runner.xcodeproj/project.pbxproj")
if not path.exists():
    print("NG: ファイルが無い:", path)
    sys.exit(2)
pbx = path.read_text(encoding="utf-8")
if "PrivacyInfo.xcprivacy in Resources" not in pbx:
    print("NG: PrivacyInfo.xcprivacy がビルドに入っていない（Copy Bundle Resources に無い）")
    sys.exit(1)
print("OK:", path)
