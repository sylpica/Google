# NotebookLM ソース一覧 — Cloud Digital Leader（CDL）

作成日：2026-11-26
用途：NotebookLM ノート「Cloud Digital Leader」用ソース整備（ノート本体は未作成。本ファイルは投入予定ソースの正本）
範囲表の正本：`docs/公式試験ガイド範囲表（2026-11-26）.md`（公式試験ガイド 2026-08-12 改定・現行6セクション版）
URL確認方法：全URLとも 2026-11-26 に browser.search の Full URLs または browser.open で実在を確認済み。推測URLは含まない。

## 試験概要（裏付け：公式認定ページ）

- Foundational／必須条件なし／90分／$99（税別）／50〜60問 多肢選択（複数選択含む）／日本語受験可／有効期間3年
- セクション配分：S1〜S5 各約18%、S6 約10%

## コアソース（全セクションの正本）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 1 | 公式試験ガイド（PDF、2026-08-12改定版） | https://services.google.com/fh/files/misc/cloud_digital_leader_exam_guide_english.pdf | S1〜S6 全小項目の正本 |
| 2 | 公式認定ページ Cloud Digital Leader | https://cloud.google.com/learn/certification/cloud-digital-leader | 試験形式・6分野概要・前提条件 |
| 3 | Google Skills 学習パス「Cloud Digital Leader Certification」（6 activities） | https://www.skills.google/paths/9 | S1〜S6（コース構成がセクションと1対1対応：Digital Transformation with Google Cloud／Exploring Data Transformation with Google Cloud／Innovating with Google Cloud Artificial Intelligence／Modernize Infrastructure and Applications with Google Cloud／Trust and Security with Google Cloud／Scaling with Google Cloud Operations） |

## S2 データ基盤（2.2 データ管理プロダクト／2.3 スマート分析・BI・ストリーミング）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 4 | Cloud Storage 概要 | https://docs.cloud.google.com/storage/docs/introduction | S2.2（オブジェクトストレージ） |
| 5 | Cloud Storage ストレージクラス | https://docs.cloud.google.com/storage/docs/storage-classes | S2.2（Standard/Nearline/Coldline/Archive/Autoclass） |
| 6 | BigQuery 概要 | https://docs.cloud.google.com/bigquery/docs/introduction | S2.2（データウェアハウス）／S2.3 |
| 7 | Cloud SQL 概要 | https://docs.cloud.google.com/sql/docs/introduction | S2.2（リレーショナルDB） |
| 8 | Firestore 概要 | https://docs.cloud.google.com/firestore/native/docs/overview | S2.2（NoSQLドキュメントDB） |
| 9 | Spanner 製品ページ | https://cloud.google.com/spanner?hl=en | S2.2（分散リレーショナルDB） |
| 10 | Spanner AI 概要 | https://docs.cloud.google.com/spanner/docs/spanner-ai-overview | S2.2／S3.2（DB×AI） |
| 11 | Looker（Google Cloud コア）概要 | https://docs.cloud.google.com/looker/docs/looker-core-overview | S2.3（BI、BigQuery×Looker） |
| 12 | Pub/Sub 概要 | https://docs.cloud.google.com/pubsub/docs/overview | S2.3（ストリーミング取り込み） |
| 13 | Pub/Sub の基礎 | https://docs.cloud.google.com/pubsub/docs/pubsub-basics | S2.3 |
| 14 | Dataflow 概要 | https://docs.cloud.google.com/dataflow/docs/overview | S2.3（ストリーム／バッチ処理） |

## S3 AI（3.2 AI offerings の価値）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 15 | BigQuery ML 概要 | https://docs.cloud.google.com/bigquery/docs/bqml-introduction | S3.2（BigQuery ML） |
| 16 | Gemini Enterprise Agent Platform — Agents | https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents | S3.2（Gemini Enterprise Agent Platform、エージェント構築） |
| 17 | Gemini Enterprise Agent Platform 入門（モデル利用開始） | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start | S3.2（基盤モデル利用、Agent Studio） |

## S4 インフラ・モダナイズ（4.2 インフラ offerings／4.3 API のビジネス価値）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 18 | Compute Engine 概要（※検索結果のFull URLどおり http 表記） | http://cloud.google.com/compute/docs/overview | S4.2（VM） |
| 19 | GKE 概要 | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/kubernetes-engine-overview | S4.2（Kubernetes／コンテナ） |
| 20 | Cloud Run 概要 | https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run | S4.2（サーバーレス、Cloud Run functions を含む） |
| 21 | Apigee とは | https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee | S4.3（API管理・収益化） |

## S5 セキュリティ／S6 運用・コスト

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 22 | IAM 概要 | https://cloud.google.com/iam/docs/overview | S5.1（認証・認可、最小権限）／S6.1（リソース階層と権限） |
| 23 | Security Command Center 概要 | https://docs.cloud.google.com/security-command-center/docs/security-command-center-overview | S5.2（セキュリティ態勢管理） |
| 24 | Cloud Armor 製品概要 | https://docs.cloud.google.com/armor/docs/cloud-armor-overview | S5.2（DDoS／WAF防御） |
| 25 | Model Armor 概要 | https://cloud.google.com/security-command-center/docs/model-armor-overview | S5.2（AIセキュリティ：プロンプト／応答のスクリーニング） |
| 26 | リソース階層 | https://docs.cloud.google.com/resource-manager/docs/cloud-platform-resource-hierarchy | S6.1（organization／folders／projects／resources） |
| 27 | Google Cloud Observability 概要 | https://docs.cloud.google.com/stackdriver/docs/observability | S6.2（Monitoring／Logging／Trace／Profiler／Error Reporting） |
| 28 | Observability ドキュメント入口 | https://docs.cloud.google.com/stackdriver/docs | S6.2 |
| 29 | Cloud Billing 予算と予算アラート | https://docs.cloud.google.com/billing/docs/how-to/budgets | S6.1（budget threshold） |
| 30 | Cloud Billing の基礎 | https://docs.cloud.google.com/docs/get-started/learn-about-billing | S6.1（TCO／コスト管理の前提） |

合計：確認済みソース **30件**（コア3＋S2 11＋S3 3＋S4 4＋S5/S6 9）

## 生成予定の Studio 素材（NotebookLM ノート作成時）

このノートで生成できる Studio 素材は全種別を生成する：

- 音声解説（Audio Overview）
- 動画解説（Video Overview）
- スライド（Slide Deck）
- クイズ（Quiz）※生成後に全件監査し、誤りがあれば再生成して収束させる
- フラッシュカード（Flashcards）※同上
- レポート（Report：ブリーフィング／学習ガイド形式）
- マインドマップ（Mind Map）
- インフォグラフィック（Infographic）
- データ表（Data Table）

## 改訂実施（2026-12-05、実測）
- 22件 → 34件。追加14件の内訳：公式ドキュメント8件（Firestore概要／Spanner製品ページ／Pub/Subの基礎／Agent Platform Agents／Compute Engine概要／Cloud Armor／Observability入口／Cloud Billingの基礎）、Model Armor の差替（旧 docs.cloud.google.com/model-armor を削除し cloud.google.com/security-command-center/docs/model-armor-overview へ）、Course study guide 4件（貼り付けテキスト形式）。
- Course study guide は URL 取り込みだとログイン画面の殻になるため、サインインして描画した本文を貼り付けテキストで投入した（C3 Innovating with AI／C4 Modernize Infrastructure／C5 Trust and Security／C6 Scaling with Operations）。
- C1 Digital Transformation と C2 Exploring Data Transformation の study guide は、当アカウントではサインイン後も access denied で入手不可（確定）。ノートには未収録。
- 最終一覧は docs/ノートブック改訂計画（2026-12-05）.md の実施記録と本ファイルの実測照合（docs/ノートブック実態照合（2026-12-05）.md）を参照。
