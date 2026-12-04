# アーカイブ・アップロードの前後で見る 10 項目

### B1 Release を自動の署名でアーカイブし、ビルドが黙って消える
- 起きる事: アップロードは「成功」なのに、ビルドの一覧に出ない。メールも来ない
- 確かめ方: アーカイブのアプリに `codesign -d --entitlements - <アプリ>.app` を打ち、`get-task-allow` が無いか false か
- 直し方: Release を手動の署名にし、Apple Distribution の証明書と App Store 用のプロファイルを指定する

### B2 「Upload succeeded」を検証の合格と思う
- 起きる事: 成功と出たのに、ビルドがいつまでも現れない
- 確かめ方: ビルドの一覧に出るまで「上がった」と数えない。API ならアップロードの記録（`/v1/buildUploads/{id}`）で状態とエラーを読む。一覧は `/v1/builds?filter[app]=<アプリの ID>`
- 直し方: エラーに書かれた物（Info.plist の説明文の不足など）を直して上げ直す

### B3 ipa を手で zip にする
- 起きる事: 書き出しが失敗したので手で zip にしたら、SwiftSupport が抜けて、アップロードのあとの検証で落ちた（エラー 90426）
- 確かめ方: ipa を展開し、`SwiftSupport/` があるか
- 直し方: 書き出しの失敗の理由を直し、`xcodebuild -exportArchive` で作り直す

### B4 版の番号を変えたのに、古い番号でアーカイブされる
- 起きる事: Flutter で `pubspec.yaml` の版を上げたのに、`flutter build ios` をせずにアーカイブして古い番号のまま
- 確かめ方: アーカイブの `Info.plist` の `CFBundleShortVersionString` と `CFBundleVersion` を読む
- 直し方: 版を上げたら、アーカイブの前に生成し直す

### B5 手動の署名で、足した機能がプロファイルに入らない
- 起きる事: entitlements に機能（Associated Domains など）を足したが、手動の署名のプロファイルに入っておらず、アーカイブが落ちる
- 確かめ方: アーカイブのエラーに「profile doesn't include the … capability」が出ていないか
- 直し方: その機能を App ID に足し、プロファイルを作り直す（自動で直る経路と直らない経路があるので、エラーの文で判断する）

### B6 API の鍵の役割が違い、アップロードが 401
- 起きる事: 解析の取得用など別の役割で作った鍵でアップロードし、401 になる
- 確かめ方: 使う鍵の役割（App Store Connect の「ユーザとアクセス」の鍵の一覧）を見る
- 直し方: アップロードは、その権限を持つ鍵を使う。鍵の取り違えが続くなら、アップロードを 1 つのスクリプトに包んで鍵を固定する

### B7 古い fastlane で Apple ID のログインができない
- 起きる事: 2026 年 9 月ごろから、古い版の fastlane で Apple ID を使う操作（プライバシーの申告など）が「Service key is empty」で失敗した。API の鍵で動く操作は影響なし
- 確かめ方: `fastlane --version` を見る
- 直し方: fastlane を上げる（自分たちは 2.240 以上で直った）

### B8 対話の無いシェルで 2 段階認証のコードを入れられない
- 起きる事: AI のエージェントや CI から Apple ID のログインを走らせると、コードの入力待ちに空が入って失敗する
- 確かめ方: その操作が 2 段階認証を求めるか
- 直し方: ログインは人が自分のターミナルで行い、できたセッションを使う

### B9 Ruby を上げたら bundler が壊れる
- 起きる事: Homebrew などで Ruby を上げたあと、fastlane が `LoadError` で全部動かなくなった
- 確かめ方: `bundle -v` と `which ruby` を見る
- 直し方: bundler を入れ直す。macOS 標準の古い Ruby を使っていないかも見る

### B10 2027 年 4 月から iOS 27 SDK でのビルドが必須
- 起きる事: Apple の告知では、2027 年 4 月から App Store Connect へのアップロードは iOS 27 SDK 以降でビルドした物だけになる
- 確かめ方: 使っている Xcode の版。上げる前に F29（UIScene・起動画面）と F28（最低対応 OS）を見る
- 直し方: 1 本で上げて起動・広告・課金を確かめてから他に広げる
