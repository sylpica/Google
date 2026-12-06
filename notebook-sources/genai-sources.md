# NotebookLM ソース一覧 — Generative AI Leader

作成日：2026-11-26
用途：NotebookLM ノート「Generative AI Leader」用ソース整備（ノート本体は未作成。本ファイルは投入予定ソースの正本）
範囲表の正本：`docs/公式試験ガイド範囲表（2026-11-26）.md`（公式試験ガイド原文に基づく4セクション）
URL確認方法：全URLとも 2026-11-26 に browser.search の Full URLs または browser.open で実在を確認済み。推測URLは含まない。

## 試験概要（裏付け：公式認定ページ）

- Foundational／必須条件なし（技術経験不問）／90分／$99（税別）／50〜60問 多肢選択（複数選択含む）／日本語受験可／有効期間3年
- セクション配分：S1 生成AIの基礎 約30%／S2 Google Cloudの生成AIサービス 約35%／S3 出力改善手法 約20%／S4 ビジネス戦略 約15%

## コアソース（全セクションの正本）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 1 | 公式試験ガイド（PDF） | https://services.google.com/fh/files/misc/generative_ai_leader_exam_guide_english.pdf | S1〜S4 全小項目の正本 |
| 2 | 公式スタディガイド（PDF、公式ワークブック） | https://services.google.com/fh/files/misc/generative_ai_leader_study_guide_english.pdf | S1〜S4（用語定義・概念整理の公式教材） |
| 3 | 公式認定ページ Generative AI Leader | https://cloud.google.com/learn/certification/generative-ai-leader | 試験形式・4分野概要・前提条件 |
| 4 | Google Skills 学習パス「Generative AI Leader Certification」（5 activities、browser.openで実在確認） | https://www.skills.google/paths/1951 | S1〜S4（5コース：Gen AI: Beyond the Chatbot／Gen AI: Unlock Foundational Concepts／Gen AI: Navigate the Landscape／Gen AI Apps: Transform Your Work／Gen AI Agents: Transform Your Organization、約7〜8時間・無料） |

## S1 生成AIの基礎（1.4 Google の基盤モデル）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 5 | Google モデル一覧（Gemini／Gemma／Imagen／Veo） | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/google-models | S1.4（基盤モデルの強みと用途） |

## S2 Google Cloud の生成AIサービス

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 6 | Gemini Enterprise Agent Platform 概要（※検索結果のFull URLどおり） | https://docs.cloud.google.com/gemini-enterprise-agent-platform?authuser=3 | S2.1（プラットフォームの強み）／S2.4 |
| 7 | Agent Platform モデル概要 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/overview | S2.4／S1.4 |
| 8 | Gemini Enterprise ドキュメント（旧 Agentspace 後継） | https://docs.cloud.google.com/gemini/enterprise/docs | S2.2（社内向け検索・会話エージェント） |
| 9 | Model Garden — モデル探索 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-garden/explore-models | S2.4（Model Garden） |
| 10 | Model Garden 製品ページ | https://cloud.google.com/model-garden | S2.4 |
| 11 | Google AI Studio／Gemini API ドキュメント | https://aistudio.google.com/docs | S2.5（Google AI Studio と Agent Studio の使い分け） |
| 12 | Gemini for Google Workspace（公式サポート） | https://support.google.com/a/users/answer/15146419 | S2.2（Gemini for Google Workspace） |
| 13 | Customer Engagement Suite | https://cloud.google.com/solutions/customer-engagement-ai | S2.3（Conversational Agents／Agent Assist／Conversational Insights／CCaaS） |

## S3 出力改善手法（3.2 プロンプト／3.3 Grounding）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 14 | Grounding 概要 | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/overview | S3.3（Grounding with Google Search 等） |
| 15 | RAG による Grounding | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/ground-responses-using-rag | S3.3／S3.1（RAG、Agent Search／RAG APIs） |
| 16 | プロンプトエンジニアリング公式ガイド（Google Developers） | https://developers.google.com/machine-learning/resources/prompt-eng | S3.2（zero-shot／one-shot／few-shot／Chain of Thought 等） |

## S4 ビジネス戦略（4.2 Secure AI／4.3 Responsible AI）

| # | ソース | URL | 裏付ける範囲 |
|---|---|---|---|
| 17 | SAIF（Secure AI Framework）公式ペーパー（PDF） | https://services.google.com/fh/files/blogs/google_secure_ai_framework_approach.pdf | S4.2（SAIF） |
| 18 | SAIF 準拠ドキュメント（Architecture Framework） | https://docs.cloud.google.com/architecture/framework/security/use-ai-securely-and-responsibly | S4.2（AIを安全・責任ある形で使う） |
| 19 | Responsible AI ドキュメント | https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/responsible-ai | S4.3／S3.1（モデルの限界・責任あるAI） |
| 20 | Model Armor 概要 | https://cloud.google.com/security-command-center/docs/model-armor-overview | S4.2（プロンプトインジェクション等の防御） |
| 21 | Security Command Center 概要 | https://docs.cloud.google.com/security-command-center/docs/security-command-center-overview | S4.2（監視・態勢管理） |
| 22 | IAM 概要 | https://cloud.google.com/iam/docs/overview | S4.2（secure-by-design、アクセス制御） |

合計：確認済みソース **22件**（コア4＋S1 1＋S2 8＋S3 3＋S4 6）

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
- 16件 → 28件。追加内訳：公式ドキュメント等8件（Agent Platform概要／Model Garden探索／AI Studioドキュメントの代替として ai.google.dev の Gemini API ドキュメント／Gemini for Workspace 公式サポート／Customer Engagement Suite／プロンプトエンジニアリング公式ガイド／SAIF準拠ドキュメント／Model Armor概要）、Course study guide 4件（貼り付けテキスト形式）。
- aistudio.google.com/docs は NotebookLM が「このタイプの URL はサポートされていません」で取り込み不可のため、計画の代替手順どおり ai.google.dev/gemini-api/docs へ差し替えた。
- Course study guide は C1「Gen AI: Beyond the Chatbot」のみ当アカウントで access denied のため未収録（確定）。C2〜C5 の4件は描画した本文を貼り付けテキストで投入した。
- タイトル重複が2組ある（Gemini for customer experience、Prompt Engineering for AI Guide）が、いずれも別URLの別ソースであり保持する。
