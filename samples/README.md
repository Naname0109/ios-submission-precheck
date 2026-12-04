# samples — 点検の考え方を確かめる小さな検査 3 本

標準ライブラリだけで動く Python 3 のスクリプト。`fixtures/` に、引っかかる例（bad）と通る例（good）を置いてある。

| ファイル | 何を見る | 終了コード |
|---|---|---|
| `check_tracking.py` | `PrivacyInfo.xcprivacy` で追跡を true にしたのに、追跡先のドメインが空 | 0 OK / 1 NG / 2 ファイル無し |
| `check_price_words.py` | フォルダの下の `*.txt`（ストアの文言）に価格の言葉 | 0 OK / 1 NG |
| `check_privacy_in_project.py` | `project.pbxproj` で `PrivacyInfo.xcprivacy` が Resources に登録されているか | 0 OK / 1 NG / 2 ファイル無し |

引数を省くと、Flutter のプロジェクトのルートで打つ前提の場所（`ios/Runner/PrivacyInfo.xcprivacy`・`metadata`・`ios/Runner.xcodeproj/project.pbxproj`）を読む。Xcode だけのプロジェクトなら、パスを引数で渡す。

## 試し方（このフォルダで）

```
python3 check_tracking.py fixtures/bad/PrivacyInfo.xcprivacy
python3 check_tracking.py fixtures/good/PrivacyInfo.xcprivacy
python3 check_price_words.py fixtures/metadata_bad
python3 check_price_words.py fixtures/metadata_good
python3 check_privacy_in_project.py fixtures/project_bad.pbxproj
python3 check_privacy_in_project.py fixtures/project_good.pbxproj
```

bad は終了コード 1、good は 0 になるはず。

## 弱い所
- `check_price_words.py` の「セール」は「セールス」も拾う。誤って止まったら、その語を外す
- `check_price_words.py` は画像の中の文字を見られない。スクリーンショットは目で見る
- `check_privacy_in_project.py` は Xcode が pbxproj に書くコメント（`/* PrivacyInfo.xcprivacy in Resources */`）を頼りにしている。いちばん確実なのは、ビルドした `.app` の中にファイルがあるかを見る事
