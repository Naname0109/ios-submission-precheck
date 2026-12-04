#!/usr/bin/env python3
"""PrivacyInfo.xcprivacy で NSPrivacyTracking が true なのに、追跡先のドメインが空なら止める。

使い方: python3 check_tracking.py [PrivacyInfo.xcprivacy のパス]
標準ライブラリだけで動く。問題なし=終了コード 0 / 問題あり=1 / ファイルが無い=2
"""
import plistlib
import sys


def check_privacy_tracking(path):
    with open(path, "rb") as f:
        p = plistlib.load(f)
    if p.get("NSPrivacyTracking") and not p.get("NSPrivacyTrackingDomains"):
        return "NSPrivacyTracking が true なのに、追跡先のドメインが空"
    return None


path = sys.argv[1] if len(sys.argv) > 1 else "ios/Runner/PrivacyInfo.xcprivacy"
try:
    err = check_privacy_tracking(path)
except FileNotFoundError:
    print("NG: ファイルが無い:", path)
    sys.exit(2)
if err:
    print("NG:", err)
    sys.exit(1)
print("OK:", path)
