# iOS アプリ 提出前の点検（Claude Code のスキル）

個人で iOS アプリを作って App Store に出している開発者が、自分の提出と審査で実際に踏んだ落とし穴を、Claude Code が読める「点検の手順」にしたものです。

> **注意**
> - これを使っても、審査に通る事は保証されません。落ちやすい所を減らすための点検です。
> - Apple Inc. とは関係のない、個人が作った物です。App Store・App Store Connect・Xcode・iOS は Apple Inc. の商標です。
> - 中身は 2026 年 12 月時点の経験です。Apple の決まりと画面は変わります。判断は必ず Apple の原文で確かめてください。

## 何ができるか

- プロジェクトのファイルを読んで確かめられる 34 項目を、Claude Code が上から確かめます（Privacy Manifest・ATT・暗号化の申告・課金画面の文・ストアの文言・開発用の接続先など）
- App Store Connect の画面でしか分からない 20 項目と、実機で目で見る 9 項目は、「ここを見てください」という一覧にして返します
- アーカイブとアップロードの前後で見る 10 項目（署名・ipa の作り方・ビルドが一覧に出ない時など）
- 結果は「確かめた・聞く事・当てはまらない」と根拠（ファイルと行）の表で返します。確かめていない物を「問題なし」とは書きません

App Store Connect への書き込み・提出・アップロードはしません。

## 入れ方

```
git clone https://github.com/<アカウント>/<リポジトリ名>.git ~/.claude/skills/ios-submission-precheck
```

プロジェクトだけで使うなら、そのプロジェクトの `.claude/skills/ios-submission-precheck/` に置きます。

## 使い方

Claude Code で、アプリのプロジェクトを開いて次のように頼みます。

- 「提出の前に点検して」
- 「審査に出す前に見て」
- 「ビルドが App Store Connect の一覧に出てこない」

`samples/` には、点検の一部を自分で検査のスクリプトにする時の見本が 3 本あります（Python・標準ライブラリだけ）。使い方は `samples/README.md`。

## 中身

| ファイル | 中身 |
|---|---|
| `SKILL.md` | Claude Code が最初に読む手順と決まり |
| `references/checks_files.md` | ファイルで確かめる 34 項目 |
| `references/checks_store.md` | App Store Connect で人が見る 20 項目 |
| `references/checks_build.md` | アーカイブ・アップロードの 10 項目 |
| `references/checks_device.md` | 実機で見る 9 項目 |
| `samples/` | 検査の見本 3 本と、試すための入力ファイル |

## 向いている人・向いていない人

- 向いている: アプリを何本も出している・更新を何度も出している・AI にコードを書かせていて細かい設定まで追いきれない・一度でも審査で落ちた事がある
- 向いていない: Apple の公式の手順の代わりを探している人（これは代わりになりません）

## 直してほしい所があったら

Issue で教えてください。Apple の決まりが変わって古くなった項目は特に助かります。

## ライセンス

`LICENSE` を見てください。
