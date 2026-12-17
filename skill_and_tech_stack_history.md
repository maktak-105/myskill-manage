# スキル・習得技術スタック 月別履歴＆層別マトリクス レポート

本レポートは、`manage` ワークスペースおよび関連する全64プロジェクト（個人開発 `project`、業務系フォルダ、店舗系 `jugo-shoten`、`obsidian-claude`、`jugo-shoten-web` 等）のソースコード、設定ファイル（`docker-compose.*.yml`、`package.json`、`requirements.txt`、`Cargo.toml`、`*.csproj`、`CMakeLists.txt`、`vercel.json`、`wrangler.jsonc` 等）、Gitコミット履歴、ファイルタイムスタンプを詳細にスキャン・解析し、**2026年3月〜12月（本格開始の5月以降を中心とする約9ヶ月間）のスキル習得・開発履歴** を層別（インフラ・コンテナ、言語、フロントエンド、バックエンド、データベース、AI/RPA/低レイヤ）に体系化したものです。

---

## 1. エグゼクティブ・サマリー（半年間の進化総括）

```mermaid
timeline
    title 2026年 スキル＆技術スタック習得タイムライン
    2026-03〜04 : 黎明期 : Python/FastAPI : 数理最適化 : Next.js/React : Supabase
    2026-05 : 本格始動期 : Qt/C++(Win32) : Vite/React : Gemini API : 展示会ナビ(Vercel公開) : Quickシリーズ始動
    2026-06 : Web＆ネイティブ展開 : Next.jsフルスタック : うどんDB(Vercel公開) : PDF高速処理(C++)
    2026-07 : 業務DX＆大規模自動化 : 製造・開発部門内製化 : 大規模RPA(Auto-X/初期GitHub Actions) : MCPツール開発
    2026-08 : ネイティブ高速化深化 : C++ユーティリティ連作 : Qt6/QML画像処理 : 7-Zip連携
    2026-09 : 多様化＆自律AI・C# : C#(.NET10/WPF/WinForms) : pywinauto/Playwright : 自律AIループ(Ralph Loop) : Claudeセカンドブレイン
        2026-10 : 自宅NAS自前クラウド＆基幹DX深化 : QNAP NAS+Docker+PostgreSQL+Cloudflare Tunnel(Auto-X/camp) : EDI解析(105コミット) : 部内部品原価実績Fastify API : 部内PostgreSQLサーバー
    2026-11 : Go/Java 25/PHP 8.4/Kotlin言語拡張＆エッジ運用 : Go (QuickNetScan/生産計画単一EXE) : Java 25 / Spring Boot 3.5 : PHP 8.4 / Laravel 12 (生産計画RBAC・監査ログ) : Cloudflare Workers (line-harness/dramlog-bar) : Kotlin会話型業務実行エンジン (kotolin-chat)
```

> [!NOTE]
> **驚異的な成長スピードと技術的守備範囲**
> - **インフラ・自前クラウド・公開運用**: クラウドSaaS任せにせず、自宅QNAP NAS上で Docker + PostgreSQL 16 + Cloudflare Named Tunnel + Cloudflare Access（ゼロトラスト）による24時間常時稼働基盤を自前構築。さらに Vercel / Supabase / Cloudflare Workers/Pages を駆使し、業務外でも実用サービス（展示会ナビPWA、うどんDB）を一般公開。
> - **フロントエンド**: Next.js/ReactのモダンWebから、PWA（Service Worker/オフライン）、Streamlit、Qt 6 (QML)、C# (WPF/WinForms)、pywebview まで、Web・デスクトップ双方のGUIを網羅。
> - **低レイヤ・ネイティブ**: C++ による Win32 API 制御、NTFS MFT/ファイル走査の超高速化、PDFレンダリング移植、Rust によるバックエンド最適化。
> - **データ＆業務基盤**: Excel/VBAレガシー資産の脱却、PostgreSQL（クラウドSupabase、部内オンプレ、自宅NASコンテナ）、EDI固定長電文パーサー、Active Directory連携。
> - **AI & RPA**: 単なるプロンプト利用にとどまらず、Gemini/OpenAI API連携、MCP (Model Context Protocol) ツール開発、自律型AIエージェントのループ駆動・自己修復テスト環境、Obsidian+Claudeによる業務セカンドブレイン、pywinauto/Playwrightによるハイブリッド自動化まで到達。

---

## 2. 技術スタック層別マトリクス (Layered Tech Stack)

| レイヤ | 技術スタック・要素技術 | 該当プロジェクト / 主な用途 |
| :--- | :--- | :--- |
| **インフラ＆クラウド運用** | **QNAP NAS (Container Station) / Docker** | [Auto-X](#Auto-X), [camp](#camp)（PostgreSQL 16、Worker、Next.js standalone、自動バックアップコンテナ群の24時間常時稼働） |
| | **Cloudflare Tunnel / Cloudflare Access** | [Auto-X](#Auto-X), [camp](#camp)（ポート開放不要のセキュアトンネル、個人メール認証ゼロトラストアクセス） |
| | **Vercel デプロイ・公開** | [FieldStyle2026](#FieldStyle2026)（展示会ナビPWA本番公開）, [udon-db](#udon-db)（香川うどんツアーDB本番公開） |
| | **Cloudflare Workers / Pages** | [jugo-shoten-web](#jugo-shoten-web)（WranglerによるエッジサーバーレスWeb配信）, [line-harness](#line-harness)（Workers + D1 + R2 上のLINE公式アカウント基盤の運用ドキュメント） |
| | **GitHub Actions** | [Auto-X](#Auto-X)（最初期のCI/CDクラウド自動化実行から自宅NAS自前インフラへの進化） |
| **主要言語** | **Python** | [myerp](#myerp), [Auto-X](#Auto-X), [genka-keisan](#genka-keisan), [jinji-db](#jinji-db), [camp](#camp), [udon-db](#udon-db)（バックエンド・自動化・データエンジニアリングの基幹） |
| | **C++** | [QuickImageView](#QuickImageView) (Qt 6), [QuickMarkPDF](#QuickMarkPDF), [QuickFolderSize](#QuickFolderSize), [QuickFileCopy](#QuickFileCopy), [QuickDiskRescue](#QuickDiskRescue)（高速I/O、Win32、メモリ・ポインタ制御） |
| | **C# (.NET 10)** | [QuickDock](#QuickDock)（Windowsデスクトップ常駐型ドッキングランチャー、WinForms / WPF）, [auto-window](#auto-window)（2026-12 に Python から全面移行。UIA3 / CDP 自動判別の Windows UI 自動化 + MCP サーバー） |
| | **TypeScript / JavaScript** | [FieldStyle2026](#FieldStyle2026), [myDB](#myDB), [suuri-chat](#suuri-chat), [SNS Management](#SNS%20Management), [jugo-shoten-web](#jugo-shoten-web), [game-tank](#game-tank) |
| | **Rust** | [myerp/erp-backend-rs](#myerp/erp-backend-rs)（数理最適化・計算集中型バックエンド）, [kako-denpyo](#kako-denpyo)（Axum 0.8 + DuckDB 1.1 単一バイナリ高速検索） |
| | **Gleam** | [gleam](#gleam)（BEAM/Erlang仮想マシン上で動作する新世代型安全言語の検証） |
| | **Go** | [QuickNetScan](#QuickNetScan)（Goroutineによる数百スレッド並行LANスキャン、Go WASM UI、単一EXE配布）, [genka-keisan](#genka-keisan)（2026-12 に見積エンジン・購入実績取込・購入履歴ビューアを Go 化） |
| | **Java (JDK 25)** | [Spring-boot](#Spring-boot)（Spring Boot 3.5 + Gradle の参照専用REST API）, [AS400](#AS400)（Spring Boot 3.5 + jt400 による IBM i 完全参照専用API） |
| | **PHP (8.4)** | [production-plan-laravel](#production-plan-laravel)（Laravel 12 + Livewire 3 + PostgreSQL 16、RBAC・監査ログ対応生産計画Web） |
| | **Kotlin (2.4)** | [kotolin-chat](#kotolin-chat)（Ktor 3 + Compose Multiplatform による会話型業務実行エンジン、更新は承認後のみ実行） |
| | **Zig (0.17)** | [QuickM2H](#QuickM2H)（高速Markdown変換コア + C++ Win32 / WebView2 デスクトップアプリ） |
| | **PowerShell / Bash** | [bunai-server](#bunai-server), [Auto-X](#Auto-X) (NAS entrypoint), [project-LLM](#project-LLM) |
| | **SQL** | PostgreSQL / SQLite 向け DDL, DML, パフォーマンスクエリ, バックアップ自動化 |
| **フロントエンド** | **React / Next.js (App Router)** | [camp](#camp) (Next.js standalone), [myerp](#myerp)（2026-12 に Bun 1.4 ランタイムへ完全移行）, [myDB](#myDB), [suuri-chat](#suuri-chat), [SNS Management](#SNS%20Management), [jugo-shoten-web](#jugo-shoten-web) |
| | **Bun 1.4（JS ランタイム / パッケージ管理 / テスト）** | [myerp](#myerp)（2026-12 に Next.js フロントエンドを npm + Node.js + Jest から Bun へ完全移行。部内サーバー本番も Bun 起動へ切替。テスト約6.1倍・ビルド約2.6倍・依存インストール約21倍・並列SSR約1.55倍） |
| | **Vite + React + PWA** | [FieldStyle2026](#FieldStyle2026)（PWA・最短ルートナビ・オフラインキャッシュ）, [jinji-db](#jinji-db) |
| | **Qt 6 / QML** | [QuickImageView](#QuickImageView), [QuickFolderSize](#QuickFolderSize)（モダンデスクトップGUI、ハードウェアアクセラレーション） |
| | **WPF / WinForms** | [QuickDock](#QuickDock)（Windowsネイティブ枠なし半透明ドックUI、ドラッグ＆ドロップ） |
| | **pywebview / WebUI** | [auto-window](#auto-window)（〜2026-11。現在は WebView2 へ移行）, [QuickDiskBench](#QuickDiskBench)（HTML/CSS/JSを用いた軽量デスクトップUI） |
| | **WebView2 + Go WASM UI** | [QuickNetScan](#QuickNetScan)（Win32 WebView2ホスト上でGo製WASM UIを表示する単一EXE） |
| | **Streamlit** | [udon-db](#udon-db)（データ探索・管理ダッシュボード） |
| **バックエンド** | **FastAPI** | [myerp](#myerp), [genka-keisan](#genka-keisan), [ap-drill](#ap-drill), [shadowing-lab](#shadowing-lab), [chumonsho-2seikan](#chumonsho-2seikan), [jinji-db](#jinji-db) |
| | **Fastify (Node.js / TypeScript)** | [buhin-jisseki](#buhin-jisseki)（購入部品原価実績DB 読取専用セキュアREST APIサーバー） |
| | **Spring Boot (Java 25)** | [Spring-boot](#Spring-boot)（購入実績DB 参照専用REST API。FastAPI・Fastify実装との3系統比較）, [AS400](#AS400)（IBM i 基幹DBへ jt400 (JDBC) で接続する完全参照専用API・Swagger UI） |
| | **Rust Backend** | [myerp/erp-backend-rs](#myerp/erp-backend-rs) (Cargoベース) |
| | **Express (Node.js)** | [QuickDiskBench](#QuickDiskBench), [seikan_2](#seikan_2) 等のローカルAPIサーバー |
| **データベース** | **PostgreSQL (QNAP NAS Docker)** | [Auto-X](#Auto-X) (`autox_db`), [camp](#camp) (`camp_db` + 14世代ローテーションバックアップ) |
| | **PostgreSQL (社内オンプレ)** | [bunai-server](#bunai-server) (部内専用サーバー自動構築・運用), [jinji-db](#jinji-db), [chumonsho-2seikan](#chumonsho-2seikan), [genka-keisan](#genka-keisan) |
| | **Supabase (PostgreSQL BaaS)** | [udon-db](#udon-db) (東京リージョン), [myDB](#myDB), [ap-drill](#ap-drill), [shadowing-lab](#shadowing-lab)（Auth/RLS/クラウド連携） |
| | **IBM i (AS/400) Db2** | [AS400](#AS400)（jt400 JDBC による SELECT / READ_ONLY 読取のみの完全参照専用接続、メニュー・CL・RPG・データフローの仕様化） |
| | **Active Directory / LDAP** | [jinji-db](#jinji-db)（組織・人事・社員情報の自動取得・同期） |
| | **Notion API / 突合** | [camp](#camp)（119シート・14MB Excelからのデータ移行、文字化けゼロDiff検証） |
| | **SQLite / キャッシュ** | [myerp](#myerp), [shadowing-lab](#shadowing-lab), 各種デスクトップツールローカルキャッシュ |
| **AI / RPA / 先端連携** | **自律AIループ / Agent Loop** | [agent-loop-demo](#loop/agent-loop-demo)（テスト失敗検知→コード自己修復→TDD自動ループ検証） |
| | **Claude × Obsidian セカンドブレイン** | [obsidian-claude](#obsidian-claude)（製造業務ヒアリング、SaaS選定基準、ナレッジ体系化） |
| | **LLM API & Agent** | Gemini API, OpenAI API, Claude API, Ollama, [suuri-chat](#suuri-chat), [shadowing-lab](#shadowing-lab) |
| | **MCP (Model Context Protocol)** | [fabric](#fabric) (Microsoft Fabric / OneLake Lakehouse連携MCPサーバー), [note](#note) |
| | **デスクトップ / Web RPA** | [auto-window](#auto-window) (pywinauto + Playwright → 2026-12 に C# / FlaUI UIA3 + CDP 直接制御へ移行), [Auto-X](#Auto-X) (170コミットの大規模自動化) |
| | **Windows Native / 低レイヤ** | Win32 API, NTFS走査, 非マウントドライブ直接アクセス ([QuickDiskRescue](#QuickDiskRescue)), 7-Zip DLL/CLI連携 ([Quick7Zip](#Quick7Zip)) |

---

## 3. 月別 習得技術・プロジェクト詳細履歴 (Monthly Timeline)

### 【2026年3月〜4月】黎明期：Webフルスタックと数理最適化の基礎確立
- **習得・活用技術**: Python, FastAPI, SQLite, 数理最適化（MILP / 設備負荷平準化）, Next.js, React, Tailwind CSS, Supabase, Google Gemini API
- **主要プロジェクト**:
  - [myerp](#myerp): 多階層BOM管理、設備負荷平準化、AIアシスタント搭載ERP。バックエンドにRust（`erp-backend-rs`）も導入。
  - [myDB](#myDB): Supabase + Next.js + Gemini AIチャットアシスタントによる自律型データベース管理。

---

### 【2026年5月】本格始動期：C++ネイティブ開発 ＆ Webツールの一般公開展開
- **習得・活用技術**: C++, Win32 API, Vite, React, TypeScript, PWA, Vercel デプロイ, Lucide Icons, メール自動化
- **主要プロジェクト**:
  - [FieldStyle2026](#FieldStyle2026): **Vite + React + PWA による展示会ナビアプリ。Vercel にデプロイし一般公開（[fieldstyle-nav.vercel.app](https://fieldstyle-nav.vercel.app)）**。東京ビッグサイトのブース検索・フロア跨ぎ最短ナビ・オフラインキャッシュを完全実装。
  - [QuickFolderSize](#QuickFolderSize): C++によるWindowsファイルシステム/フォルダサイズ高速算出ユーティリティ（「Quickシリーズ」の第1弾）。
  - [map_maker_cl](#map_maker_cl): Pythonによる地図・マップデータ生成。
  - [mail_manage](#mail_manage): FastAPI + Win32/Outlook連携によるメール管理・自動化。
  - [game-tank](#game-tank): Vite + HTML5 Canvas/JavaScript による軽量ブラウザゲーム。

---

### 【2026年6月】Web＆ネイティブ双方の本格展開とC++高速化 ＆ 店舗DB公開
- **習得・活用技術**: C++（PythonからのC++高速化移植）, Streamlit, Next.js, Supabase, Vercel, Google Maps API, AIエージェント設計
- **主要プロジェクト**:
  - [udon-db](#udon-db) (145コミット): **Supabase (PostgreSQL 東京リージョン) + Vercel による香川うどん店舗・履歴データベース**。7テーブル構成、Google Maps座標連携、Vercel Serverlessによる一般公開運用。
  - [QuickMarkPDF](#QuickMarkPDF) (122コミット): PDF透かし・印影高速捺印ツール。PythonプロトタイプからC++へのポーティングを行い、ボトルネック解消と劇的な高速化を達成（`CPP_PORT_POSTMORTEM.md` に詳細記録）。
  - [suuri-chat](#suuri-chat): 数理的思考と詩的感性を併せ持つAI相談チャット（Next.js + Tailwind + LLM）。
  - [SNS Management](#SNS%20Management): Next.js + PostgreSQL によるSNS運用管理システム。
  - [note](#note): note執筆・自動投稿ワークフロー。

---

### 【2026年7月】基幹業務DX化 ＆ 大規模RPA・初期クラウド自動化・MCP
- **習得・活用技術**: Playwright, GitHub Actions (CI/CD自動実行), Microsoft Fabric / OneLake Lakehouse, MCP (Model Context Protocol), 大規模業務自動化
- **主要プロジェクト**:
  - [Auto-X](#Auto-X) (170コミット): 業務プロセスのフルオートメーションを実現する大規模自動化基盤。**初期は GitHub Actions によるクラウド自動実行を採用**し、のちに自宅NASのDocker環境へ自律発展。
  - [genka-keisan](#genka-keisan): 従来の「Excel＋VBAマクロ」による原価見積業務を、FastAPI + PostgreSQL + Web内製システムへ移行するDX基盤。2026-12 には見積エンジン本体・購入実績取込・購入履歴ビューアを Go（Huma v2 / chi / pgx）へ移植。
  - [fabric](#fabric): Microsoft Fabric / OneLake LakehouseをAIエージェントから操作するためのMCPツール開発。
  - [seikan_2](#seikan_2): 製缶・受発注業務DXシステム。

---

### 【2026年8月】「Quick」シリーズ（C++ / Qt 6 / 高速ネイティブGUI）の爆発期 ＆ データクレンジング
- **習得・活用技術**: Qt 6, QML, CMake, C++, 7-Zip内部連携, Win32 I/O, Notion API, 文字コード突合
- **主要プロジェクト**:
  - [QuickImageView](#QuickImageView): Qt 6 + QML + CMake + C++ による超軽量・高速画像ビューア＆編集ソフト。
  - [QuickFileCopy](#QuickFileCopy): Windows 10/11ネイティブ高速ファイルコピーツール（Win32バッファリング制御）。
  - [QuickDiskBench](#QuickDiskBench): ディスク速度ベンチマークツール（CrystalDiskMark風）。
  - [Quick7Zip](#Quick7Zip): 7-Zipエンジンを活用したモダンフロントエンド。
  - [camp](#camp) (第1期): 119シート・14MBの膨大なキャンプExcelデータをNotionへ移行。Unicodeエスケープによる文字化けを解明・生文字変換で文字化けゼロの精密突合を完遂。

---

### 【2026年9月】自律型AIループ・Claude連携・C#デスクトップ・Windows RPA
- **習得・活用技術**: 自律AIエージェント設計 (Ralph Loop / Agent Loop), Claude連携・ナレッジ体系化 (Obsidian), C# (.NET 10 / WPF / WinForms), pywebview, pywinauto, 音声・言語学習, Gleam言語, ローカルLLM環境ハック (Ollama/ComfyUI/Continue)
- **主要プロジェクト**:
  - [agent-loop-demo](#loop/agent-loop-demo): **自律型AIエージェントの自律ループ検証**。テストコードのFAILをAIが自己検知し、コード修正・再テスト合格まで自律実行するRalph Loop基盤を構築。
  - [obsidian-claude](#obsidian-claude): **Claudeと連携したナレッジベース・セカンドブレイン構築**。現場ヒアリング、製造ライン（ステータ部品・溶接工程）、原価見積ロジック、SaaSベンダー選定基準（データ主権・ポータビリティ）を詳細に体系化。
  - [QuickDock](#QuickDock): **C# (.NET 10 / WinForms / WPF)** によるWindows枠なしフローティングドックランチャー。
  - [auto-window](#auto-window): pywinauto（Win32/UIAアプリ操作）＋ Playwright（Web自動化）＋ pywebview（デスクトップUI）による完全脱商用RPAの内製基盤。2026-12 に C# (.NET 10) へ全面移行し、UIA3（FlaUI）/ Chrome DevTools Protocol の自動判別、MCP サーバー、WebView2 画面インスペクタを実装。
  - [shadowing-lab](#shadowing-lab): 英語音声のリンキング・弱形学習Webアプリ（FastAPI + Supabase + LLM）。
  - [ap-drill](#ap-drill): 応用情報技術者（AP）試験対策ドリルシステム。
  - [mont-simu](#mont-simu) (205コミット): モンテカルロシミュレーション / 数理解析GUI。
  - [QuickDiskRescue](#QuickDiskRescue): Windowsがマウントできない破損ドライブからデータを直接抽出するC++レスキューツール。
  - [gleam](#gleam): 型安全な関数型言語Gleamの環境構築と検証。
  - [project-LLM](#project-LLM) / [LLM-manage](#LLM-manage): ローカルLLM（Ollama, ComfyUI, Continue VSCode拡張のCSS修正パッチ）環境の最適化・調査。

---

### 【2026年10月】自宅NAS自前クラウド・ゼロトラスト運用 ＆ EDI・社内PostgreSQL基盤
- **習得・活用技術**: QNAP NAS (Container Station), Docker Compose, PostgreSQL 16 コンテナ運用, Cloudflare Named Tunnel, Cloudflare Access (ゼロトラスト個人認証), 14世代ローテーションバックアップ, 得意先ユニーク調達EDI電文パース, オンプレPostgreSQLサーバー構築・運用（PowerShell）, Active Directory (AD) 連携, Fastify (TypeScript高速REST API), Power Apps Code Apps SDK
- **主要プロジェクト**:
  - `Auto-X` (自宅QNAP NAS Dockerへ移行・24時間常時稼働化)
  - `camp (campDB)` (Next.js standalone + PostgreSQL 16 コンテナ + 14世代バックアップ)
  - `chumonsho-2seikan` (大手自動車調達EDI固定長Shift_JIS電文パース・正規化、105コミット)
  - `buhin-jisseki` (Fastify + TypeScript による原価実績読取専用REST APIサーバー)
  - `bunai-server` (PowerShellによる部門オンプレPostgreSQLサーバー自動構築)
  - `jinji-db` (Active Directory組織・社員マスタ自動巡回同期基盤)
  - `PowerApps_CodeApp` (React 19 + Vite によるコードファーストPowerApps基盤)
  - `ikusei-taikei-2026` (STAR法キャリア標準化)

---

### 【2026年11月】Go / Java 25 / PHP 8.4 / Kotlin 言語拡張 ＆ エッジ基盤 ＆ マルチスタック実装
- **習得・活用技術**: Go (Goroutine並行処理 / WebView2 + Go WASM UI / 単一EXE配布), Java 25 / Spring Boot 3.5 / Gradle (Kotlin DSL), Cloudflare Workers / D1 / R2 (エッジ本番運用), 同一APIの3系統実装比較（FastAPI / Fastify / Spring Boot）, Kotlin 2.4 / Ktor 3 / Compose Multiplatform（会話型業務実行エンジン）
- **主要プロジェクト**:
  - `QuickNetScan` (Go言語、数百Goroutine並行走査の単一EXE高速LANスキャナー、WebView2 UI)
  - `Spring-boot` (Spring Boot 3.5 + Java 25 + Gradle による購入実績REST API、3系統比較整理)
  - `line-harness` (Cloudflare Workers + D1 + R2 によるLINE公式アカウント基盤)
  - `dramlog-bar` (Cloudflare Workers + TypeScript によるバー向けデジタルメニュー＆記録Webアプリ)
  - `production-plan-laravel` (PHP 8.4 / Laravel 12 + Livewire 3 によるRBAC・監査ログ対応生産計画システム)
  - `production-plan-go` (同一PostgreSQL DBを共有する Go + React 19 単一バイナリ生産計画システム・セキュリティ自動監視搭載)
  - `kotolin-chat` (Kotlin + Ktor 3 + Compose Multiplatform による、会話から業務システムを操作し更新は承認後のみ実行する汎用会話エンジン)

---

### 【2026年12月（現在）】Zig 言語導入 ＆ レガシー Adobe AIR/Flex 基幹モダナイゼーション
- **習得・活用技術**: Zig 0.17 (Markdown変換コア + C++ Win32 / WebView2), Go 1.27 / Huma v2 (OpenAPI 3.1) / Chi, React 19 / Tailwind CSS v4 / TanStack (Table・Virtual・Query) / Zustand / ECharts 6, SQL Server (`go-mssqldb` / 4層読取専用防御), SWF仕様自動抽出 (108画面), Rust (Axum 0.8 / Tokio / calamine / Rayon), DuckDB 1.1 (組込列指向DB・無停止世代切替), PowerShell夜間自動取込, C# (.NET 10) / FlaUI (UIA3) / Chrome DevTools Protocol 直接制御 / 自作 MCP サーバー, Go 単一バイナリ化 (原価見積エンジン・購入実績取込・pg_trgm 索引), Bun 1.4 (Next.js ランタイム・パッケージ管理・bun test / Happy DOM), Spring Boot 3.5 + jt400 (IBM i JDBC 参照専用), fontTools / pyclipper (日本語TTF生成)
- **主要プロジェクト**:
  - `QuickM2H` (Zig 0.17 変換コア + C++ Win32 / WebView2 による高速 Markdown→HTML エディタ)
  - `shisaku-clone` (Adobe AIR/Flex 基幹システムの Go 1.27 + React 19 モダナイゼーション、4層読取専用防御・108画面仕様自動抽出・6,000万行超高速照会)
  - `kako-denpyo` (Rust [Axum 0.8 / calamine / Rayon] ＋ DuckDB 1.1 単一バイナリによる月次Excel並列取込・無停止切替・高速検索システム)
  - `auto-window` (Python 版から C# (.NET 10) へ全面移行。UIA3 / CDP 自動判別・MCP サーバー・WebView2 GUI)
  - `genka-keisan` (見積エンジン・購入実績取込・購入履歴ビューアを Go へ移植、pg_trgm 索引で高速検索)
  - `myerp` (Next.js フロントエンドを Bun 1.4 へ完全移行。パッケージ管理・ランタイム・テストを一本化し、テスト約6.1倍・ビルド約2.6倍・並列SSR約1.55倍を実測)
  - `AS400` (IBM i (AS/400) 基幹DBへ jt400 で完全参照専用に接続する Spring Boot 3.5 REST API ＋ React 19 探索・トレーサビリティ検索ポータル)
  - `QuickFonts` (Python + fontTools / pyclipper ＋ WebView2 による日本語TrueTypeフォント作成アプリ。JIS第3水準を含む8,302文字・筆ペン調の止め・はね・払い)
  - `Auto-X` (190コミット到達、NAS自動監視・巡回の継続的機能強化)
## 4. 総評・スキルの強み

1. **「自前プライベートクラウドからパブリッククラウド公開まで」完結できるインフラ・運用力**
   - クラウドSaaSやベンダーに依存せず、自宅QNAP NAS上でDocker+PostgreSQL+Cloudflare Tunnelによる24時間常時稼働基盤をゼロから立ち上げ、Cloudflare Accessによるゼロトラスト認証まで実装。さらにVercelやSupabaseを用いて業務外の実用サービス（展示会ナビPWA、うどんDB）を即座に一般公開・運用できる高度な自律インフラ構築力を証明しています。
2. **「業務課題の発見」から「低レイヤ/ネイティブでの根本解決」まで一気通貫で完結できる実行力**
   - 現場のExcelマクロやEDI固定長電文の課題を、単なるWeb化にとどまらず、Active Directory連携やオンプレPostgreSQLサーバー構築まで自らやり切る実務推進力があります。
3. **高速化・パフォーマンスへの強いこだわり**
   - Pythonでプロトタイプを作った後、パフォーマンスが求められる領域（PDF透かし、ファイルコピー、ディスク救出、画像閲覧）では迷わず **C++ (Qt 6, Win32 API)** や **Rust** を投入し、ベンチマークと高速化を徹底しています。
4. **最新技術（AI / MCP / 自律AIループ / .NET 10 / Gleam / Go / Java 25 / PHP 8.4 / Kotlin / Zig）へのキャッチアップと即時実践力**
   - Anthropic提唱のMCP (Model Context Protocol) をいち早く導入してFabric Lakehouseと接続したり、テスト駆動で自律修正するAIエージェントループ（Ralph Loop）の構築、Obsidian連携による業務ナレッジベース化、.NET 10でのWPF/WinFormsアプリ開発など、技術の選定眼と適応力が極めて秀逸です。
