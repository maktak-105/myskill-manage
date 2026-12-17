# プロジェクト解析・スキルマッピング ツール集

このフォルダには、`source` 配下の各プロジェクトフォルダ（個人開発・業務系・店舗系などのサブフォルダ）を自動走査・解析し、月別技術スタックおよびケイパビリティマップを生成した各種スクリプトとデータが格納されています。

## 含まれるツール一覧

- **`rescan_git.py`**: 複数ルート配下の全フォルダを走査し、`curated_analysis.json` との差分（コミット数・最終更新日・未登録フォルダ）を表示する。`--apply` で運用メモの規則どおりにマージする（2026-12 のフォルダ構成変更に対応した現行の再スキャン手段）
- **`analyze_projects.ps1`**: PowerShellによる各プロジェクトの作成日・更新日・Gitコミット履歴および設定ファイル走査スクリプト
- **`curate_stack.py`**: 自作ソースコード（node_modulesやvenv等を除く）を精査し、言語・フロントエンド・バックエンド・DB・AI/RPAスタックを判定するスクリプト
- **`accurate_monthly.py`**: Git初回コミット日および実ディレクトリ作成日に基づく着手月の精密判定スクリプト
- **`inspect_quick_and_core.py`**: Quickシリーズおよび主要プロジェクトのREADME・拡張子別ファイル数を詳細調査するスクリプト
- **`print_summary.py`**: 月別サマリーと新規習得技術をコマンドライン上に整形表示するスクリプト
- **`scan_summary.json` / `curated_analysis.json`**: 解析結果のスキャンデータ（JSON形式）

## 実行方法例
```powershell
# 月別サマリーの再表示
python print_summary.py

# プロジェクト再スキャン（差分確認 → 適用）
python rescan_git.py
python rescan_git.py --apply
```

## 走査ルートの設定（2026-12-15〜）

- `source` 直下が用途別サブフォルダに分割されたため、`rescan_git.py` は走査ルートを **`scan_roots.local.txt`（1行1パス・Git管理外）** から読みます。業務用フォルダ名を公開リポジトリに載せないための分離です。ファイルが無い場合は `~\source\project` のみを走査します。
- フォルダ名と登録名が異なるもの（フォルダ名変更・リポジトリ名との差）は `rescan_git.py` の `ALIASES` / `SUBDIR_PROJECTS` / `NESTED_SUM` で対応付けています。フォルダ名を変えたらここを更新してください。
- `curate_stack.py` などの旧スクリプトは単一ルート（`~\source\project`）前提のままです。スタック自動判定が必要なときだけ参考に使ってください。

## 更新手順（2026-11-19 時点の運用メモ）

- 公開用に `curate_stack.py` などの `base_dir` は伏せ字（`~\source\project`）になっています。実行時は **実パスへ書き換えた複製をリポジトリ外で実行**し、実パス版をコミットしないでください。
- スクリプトの出力は `name / start_month / start_date / commit_count / languages / frontend / backend / database / tools_infra / desc` のみです。公開用の `latest_date / display_month / desc_ja / desc_en` は手キュレーション項目なので、**既存の `curated_analysis.json` にマージ**して更新します（技術スタックの自動判定は先頭40ファイルのキーワード一致のため判定がぶれます。既存プロジェクトでは `commit_count` と `latest_date`（新しくなる場合のみ）を更新し、スタック欄は手キュレーション値を維持）。
- 新規プロジェクトの着手日は、ファイル時刻ではなく **Git 初回コミット日** を採用します（コピーでファイル時刻が実態より古くなるため）。
- 説明文は READMEの転記ではなく **中立表現で書き起こします**（社内サーバー名・DB名・アカウントID・個人ハンドル・社内組織名を含めない）。
- `index.html` の `rawProjects` は `json.dumps(curated_analysis.json, ensure_ascii=False)` と完全一致する埋め込みです。更新時は丸ごと再生成し、`skill_capability_map.html` は `index.html` と同一内容に保ちます。

## 更新履歴

- **2026-12-17**: Bun 移行の反映と再スキャン。64プロジェクト / 1,789コミット / 15言語。
  - 依頼: Bun を使って2件ほどプロジェクトを改修したので最新情報に更新する（記録してから着手）。
  - Bun 利用の確認結果: 走査ルート全体の `bun.lock` / `bunfig.toml`・Bun コマンド記述・Git ログ・各AIのセッション履歴を確認したが、Bun 化されていたのは **myerp（erp-frontend）1件のみ**。2件目は特定できず。
  - myerp: Next.js フロントエンドを Bun 1.4.5 へ完全移行（パッケージ管理・`bun --bun` ランタイム・Jest→`bun test`）。説明文・`frontend`（Next.js 追加）・`tools_infra`（Bun 1.4）を更新し、各ドキュメントとダッシュボードに12月の実績（テスト約6.1倍・ビルド約2.6倍・並列SSR約1.55倍）を追記。
  - コミット数・最終更新日（`rescan_git.py --apply`）: camp, genka-keisan, myDB, myerp, production-plan-laravel, shisaku-clone, SNS Management, suuri-chat（多くは 12/16 の Next.js 16.5.2 セキュリティ更新）。
  - 新規: `AS400`（Spring Boot 3.5 + jt400 による IBM i 完全参照専用 API ＋ React 19 ポータル。Git 初回コミット 2026-12-16）、`QuickFonts`（Python + fontTools / pyclipper + WebView2 の日本語TTF作成アプリ。Git 無しのため commit_count=0、着手日はフォルダ内最古ファイル日 2026-12-15）。
  - 対象外: `uipath-tools`（既存RPAワークフローの分析資料のみで開発コードなし）を `rescan_git.py` の `EXCLUDE` に追加。
  - ダッシュボードの古い表記「All 50 Projects」「portfolio of 50」を 64 に修正。
  - 指摘対応: Bun を「インフラ & クラウド」に分類していた誤りを修正。Bun は JS ランタイム＋ツールチェーン（パッケージ管理・テストランナー）なので、Gradle 等と同じ「ライブラリ & ツールキット」列、フレームワーク／ランタイムのタイムライン、技術ノートの「バックエンド・API・中間ツール」（Jest の隣）、スタック履歴の「フロントエンド」群（Next.js の直後）へ移動。`curated_analysis.json` の `tools_infra` は「ツール・インフラ」共通欄（Gradle / Pest と同じ扱い）のため維持。

- **2026-12-15**: `source` 配下のフォルダ構成変更（業務系・個人開発・店舗系のサブフォルダへ分割、一部フォルダ名変更）に伴い全フォルダを再スキャン。62プロジェクト / 1,752コミット / 15言語。
  - 依頼: フォルダ構成を変えたので一通りスキャンして最新化する（記録してから着手）。
  - フォルダ名変更の対応付け: `過去伝票`→kako-denpyo、`試作システム`→shisaku-clone、`konyu-buhin`→Spring-boot、`dramlog-alma`→dramlog-bar、`___appli-template`→quick-app-template。生産計画は1リポジトリ（original / clone / clone2）へ統合されたため、`clone`→production-plan-laravel、`clone2`→production-plan-go としてサブフォルダ単位で集計。
  - コミット数・最終更新日（ローカル HEAD 基準）: auto-window, buhin-jisseki, dramlog-bar, FieldStyle2026, game-tank, genka-keisan, jinji-db, kako-denpyo, kotolin-chat, obsidian-claude（root / personal / work の3リポ合算 16）, production-plan-laravel, QuickImageView, shisaku-clone。最終更新日のみ: production-plan-go（統合リポのため件数は登録値 6 を維持）, AI_mensetsu / PowerApps_CodeApp（Git 無し。README 等・package.json の実編集日）。
  - 内容更新: auto-window（Python 版を削除し C# (.NET 10) へ全面移行。FlaUI UIA3 / CDP 自動判別・MCP サーバー・WebView2 GUI）、genka-keisan（見積エンジン・購入実績取込・購入履歴ビューアを Go 化、旧 Python 見積エンジン削除）、kotolin-chat（web_search ツール追加）。各ドキュメントは9月時点などの経緯を残し、12月の移行として追記。
  - 走査ルート外で登録値維持: design-system, QuickAppsTest, SQC-Master, panzer-vor（GitHub のみ・push 日更新なし）、jugo-shoten-web（`source` 外に旧1コミット版のみ残存）。
  - 対象外: `project\試作システム`（`.tmp_cwd` のみの残骸）、`rikonico`、`_rules`。

- **2026-11-30**: 59プロジェクト / 1,670コミット / 14言語に更新。
  - コミット数・最終更新日: myDB, QuickFolderSize, genka-keisan, auto-window, gleam, Spring-boot（ローカル HEAD 基準）、dramlog-bar（GitHub API 基準）。
  - gleam: `start_date` が `1970-01-01` になっていた不具合を Git 初回コミット日 `2026-09-28` に修正。Web GUI（mist + wisp）化を説明文に反映。
  - 新規: `kotolin-chat`（Kotlin / Ktor 3 / Compose Multiplatform。コミット前のため commit_count=0、着手日はフォルダ作成日）。言語に Kotlin を追加。
  - 対象外: `rikonico`（サイトレビュー用メモのみで開発プロジェクトではない）。
  - 注意: コミット数は `git log`（HEAD）で数える。`--all` だと Cline のチェックポイント ref まで数えて過大になる（例: gleam 15 → 214）。
  - production-plan-laravel / production-plan-go はローカル・GitHub（maktak-105）とも所在が確認できず、前回値を維持。
