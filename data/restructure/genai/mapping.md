# GenAI Leader Skillsパス再構成 マッピング表（2026-12-05）

ステージング成果物（`data/restructure/genai/lessons.json`／`questions.json`）と設計資料（`docs/Skillsモード設計資料（2026-12-04）.md`、パス1951）の対応表である。レッスン本文と新規問題は全てオリジナル執筆であり、Skills の本文・クイズ問題文の複写は含まない。各レッスンには原典へのリンク（sourceUrl）を保持する。

## コース／モジュール → レッスン → クイズ問題

### コース1：Gen AI: Beyond the Chatbot（レッスン13本）

#### モジュール0：Course introduction

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c1-l01 | 生成AIリーダーに求められる視点 | https://www.skills.google/paths/1951/course_templates/1268/video/638548 |

（このモジュールにクイズはない）

#### モジュール1：Introduction to gen AI for businesses

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c1-l02 | チャットボットを超える生成AIの定義 | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638549 |
| sk-c1-l03 | 生成AIが業務と業界にもたらす変化 | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638550 |
| sk-c1-l04 | マルチモーダル生成AIとAgent Platform | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638551 |

モジュール末クイズ（sk-c1-q1、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c1-q1-1 | 生成AIの定義と従来型AIとの違いの判別 | 新規 | 2 | sk-c1-l02 |
| sk-c1-q1-2 | 生成AIのビジネスインパクト（業務機能横断の変革）の説明 | 新規 | 2 | sk-c1-l03 |
| sk-c1-q1-3 | 増強と自動化の使い分け判断 | 新規 | 2 | sk-c1-l03 |
| sk-c1-q1-4 | マルチモーダル生成AIが有効なユースケースの特定 | 新規 | 1 | sk-c1-l04 |
| sk-c1-q1-5 | Agent Platformの役割と位置づけ | 再利用（gen-s1-063） | 2 | sk-c1-l04 |

#### モジュール2：Introduction to gen AI foundations

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c1-l05 | 基盤モデルの基礎と適応の仕組み | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638553 |
| sk-c1-l06 | Geminiの活用場面から見る基盤モデルの働き | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638554 |
| sk-c1-l07 | プロンプトがモデル出力を方向づける仕組み | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638555 |
| sk-c1-l08 | Geminiアプリでのプロンプト実践 | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638556 |

モジュール末クイズ（sk-c1-q2、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c1-q2-1 | 基盤モデルの特徴（多様なデータで学習し多用途へ適応できる点） | 再利用（gen-s1-005） | 2 | sk-c1-l05 |
| sk-c1-q2-2 | 従来型AIモデルと基盤モデルの違い | 新規 | 2 | sk-c1-l05 |
| sk-c1-q2-3 | Googleの基盤モデルのユースケース適用 | 新規 | 2 | sk-c1-l06 |
| sk-c1-q2-4 | プロンプトの役割（入力がモデル出力を方向づけること） | 新規 | 2 | sk-c1-l07 |
| sk-c1-q2-5 | プロンプトエンジニアリングが価値最大化に効く理由 | 新規 | 2 | sk-c1-l07, sk-c1-l08 |

#### モジュール3：Gen AI strategy

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c1-l09 | AIファースト企業とGoogleの強み | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638558 |
| sk-c1-l10 | 成功する生成AI戦略と導入ステップ | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638559 |
| sk-c1-l11 | ユースケースの発掘と優先順位付け | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638560 |
| sk-c1-l12 | 人間を中心に据えた生成AI導入 | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638561 |
| sk-c1-l13 | AI支援の字幕生成に見る生成AI活用 | https://www.skills.google/paths/1951/course_templates/1268/html_bundles/638562 |

モジュール末クイズ（sk-c1-q3、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c1-q3-1 | AIファースト企業の特徴とGoogleの強みの特定 | 新規 | 2 | sk-c1-l09 |
| sk-c1-q3-2 | 生成AIソリューション導入の推奨ステップの順序と要点 | 新規 | 2 | sk-c1-l10 |
| sk-c1-q3-3 | ユースケースの発掘と優先順位付けの判断 | 新規 | 2 | sk-c1-l11 |
| sk-c1-q3-4 | 人間を中心に据えた導入の考え方 | 新規 | 2 | sk-c1-l12 |
| sk-c1-q3-5 | 具体ユースケース（字幕生成）における生成AI活用の要点 | 新規 | 2 | sk-c1-l13 |

### コース2：Gen AI: Unlock Foundational Concepts（レッスン12本）

#### モジュール1：Core gen AI concepts

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c2-l01 | 基礎概念の全体像：生成AIを学ぶ地図 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652141 |
| sk-c2-l02 | AI・機械学習・生成AIの定義と包含関係 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652142 |
| sk-c2-l03 | データとは何か：モデル性能を決める土台 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652143 |
| sk-c2-l04 | データタイプ：構造化・非構造化とラベルの有無 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652144 |
| sk-c2-l05 | 学習の種別：教師あり学習・教師なし学習・強化学習 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652145 |
| sk-c2-l06 | Google Cloudでデータを学習に変える流れ | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652146 |

モジュール末クイズ（sk-c2-q1、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c2-q1-1 | AI・ML・生成AIの定義と包含関係の判別 | 再利用（gen-s1-001） | 2 | sk-c2-l02 |
| sk-c2-q1-2 | データの質と多様性がモデル性能を左右する理由の説明 | 新規 | 2 | sk-c2-l03 |
| sk-c2-q1-3 | データタイプ（構造の有無とラベルの有無）の判別と区分 | 新規 | 2 | sk-c2-l04 |
| sk-c2-q1-4 | 学習タイプ（教師あり／教師なし／強化学習）の課題への適合判定 | 新規 | 2 | sk-c2-l05 |
| sk-c2-q1-5 | MLライフサイクル5段階の順序と各段階の役割 | 再利用（gen-s1-021） | 2 | sk-c2-l06 |

#### モジュール2：Foundation Models

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c2-l07 | 深層学習・生成AI・基盤モデルの関係 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652148 |
| sk-c2-l08 | 基盤モデルの選定観点 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652149 |
| sk-c2-l09 | 基盤モデルの限界とGoogleの対処戦略 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652150 |
| sk-c2-l10 | 限界を克服するテクニックの使い分け | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652151 |

モジュール末クイズ（sk-c2-q2、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c2-q2-1 | 深層学習と基盤モデルの関係の説明 | 新規 | 2 | sk-c2-l07 |
| sk-c2-q2-2 | 基盤モデルの限界（ナレッジカットオフとハルシネーション）の特定 | 再利用（gen-s3-006） | 2 | sk-c2-l07, sk-c2-l09 |
| sk-c2-q2-3 | モデル選定の判断軸（要件が属する選定観点の特定） | 再利用（gen-s1-031） | 2 | sk-c2-l08 |
| sk-c2-q2-4 | 基盤モデルの限界へのGoogle推奨戦略（限界を前提に複合的に対処する進め方）の説明 | 新規 | 2 | sk-c2-l09 |
| sk-c2-q2-5 | 限界克服テクニック（RAGとファインチューニング）の使い分け | 再利用（gen-s3-012） | 2 | sk-c2-l10 |

#### モジュール3：Building AI securely and responsibly

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c2-l11 | Secure AI：AI特有の脅威と防御 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652153 |
| sk-c2-l12 | Responsible AI：原則と組織の実践 | https://www.skills.google/paths/1951/course_templates/1265/html_bundles/652154 |

モジュール末クイズ（sk-c2-q3、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c2-q3-1 | Secure AIの要点（SAIFによるAIリスク管理と対策の体系化） | 再利用（gen-s4-014） | 1 | sk-c2-l11 |
| sk-c2-q3-2 | セキュアな開発・導入の実践（設計段階から安全性を作り込む原則） | 再利用（gen-s4-015） | 2 | sk-c2-l11 |
| sk-c2-q3-3 | 責任あるAIの原則と実践（透明性と人間参加型の取り組み） | 再利用（gen-s4-028） | 2 | sk-c2-l12 |
| sk-c2-q3-4 | バイアスと公平性への対応（発生源の確認と属性ごとの評価） | 新規 | 2 | sk-c2-l12 |
| sk-c2-q3-5 | Secure AIとResponsible AIの区別と両立 | 新規 | 3 | sk-c2-l11, sk-c2-l12 |

### コース3：Gen AI: Navigate the Landscape（レッスン13本）

#### モジュール1：The gen AI landscape

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c3-l01 | ランドスケープから生成AIソリューションを読む | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651196 |
| sk-c3-l02 | 生成AIスタックの5層とその上下関係 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651197 |

（このモジュールにクイズはない）

#### モジュール2：Gen AI agents and applications

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c3-l03 | エージェントと生成AIアプリケーションの位置づけ | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651198 |
| sk-c3-l04 | エージェントの動作要素：モデル・推論・ツール | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651199 |
| sk-c3-l05 | モデル単体を超えるエージェントの価値 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651200 |

モジュール末クイズ（sk-c3-q1、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c3-q1-1 | 5層におけるエージェント層とアプリケーション層の上下の位置関係 | 新規 | 2 | sk-c3-l02, sk-c3-l03 |
| sk-c3-q1-2 | エージェントと通常の生成AIアプリケーションの違い | 新規 | 2 | sk-c3-l03 |
| sk-c3-q1-3 | エージェントの動作要素であるモデル・推論・ツールの組み合わせ | 新規 | 1 | sk-c3-l04 |
| sk-c3-q1-4 | モデル単体では得られないエージェントの価値 | 新規 | 2 | sk-c3-l05 |
| sk-c3-q1-5 | 業務課題に対するエージェント適用の判定 | 新規 | 3 | sk-c3-l03, sk-c3-l05 |

#### モジュール3：Gen AI platform to infrastructure

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c3-l06 | プラットフォーム層とAgent Platformの役割 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651202 |
| sk-c3-l07 | モデル層とModel Gardenによるモデルへのアクセス | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651203 |
| sk-c3-l08 | 製造業ユースケースで読む各層の対応 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651204 |
| sk-c3-l09 | インフラ層：AI最適化インフラと計算資源 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651205 |

モジュール末クイズ（sk-c3-q2、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c3-q2-1 | プラットフォーム層の役割と主要製品 | 再利用（gen-s1-061） | 2 | sk-c3-l06 |
| sk-c3-q2-2 | モデル層とModel Gardenの役割 | 新規 | 2 | sk-c3-l07 |
| sk-c3-q2-3 | 製造業ユースケースにおける各層への対応付け | 新規 | 3 | sk-c3-l08 |
| sk-c3-q2-4 | インフラ層におけるTPUやGPUなどAI最適化計算基盤の特徴 | 再利用（gen-s1-060） | 2 | sk-c3-l09 |
| sk-c3-q2-5 | 課題に応じた参入する層の選択 | 新規 | 2 | sk-c3-l06, sk-c3-l07, sk-c3-l09 |

#### モジュール4：Where in the landscape

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c3-l10 | エッジAIが適する条件：レイテンシとオンデバイス処理 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651207 |
| sk-c3-l11 | プロジェクト資源の見積り：人・コスト・時間 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651208 |
| sk-c3-l12 | ソリューション要件の整理：課題・制約・成功条件 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651209 |
| sk-c3-l13 | ソリューションの選択と維持・運用 | https://www.skills.google/paths/1951/course_templates/1261/html_bundles/651210 |

モジュール末クイズ（sk-c3-q3、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c3-q3-1 | エッジAIが適する条件の判定 | 新規 | 3 | sk-c3-l10 |
| sk-c3-q3-2 | プロジェクト資源である人・コスト・時間の観点 | 新規 | 2 | sk-c3-l11 |
| sk-c3-q3-3 | ソリューション要件の整理方法 | 新規 | 2 | sk-c3-l12 |
| sk-c3-q3-4 | ソリューション選択におけるビジネス要因 | 新規 | 2 | sk-c3-l13 |
| sk-c3-q3-5 | 選択後の維持・運用の要点 | 新規 | 2 | sk-c3-l13 |

### コース4：Gen AI Apps: Transform Your Work（レッスン13本）

#### モジュール1：Gen AI for productivity

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c4-l01 | 生成AIアプリで仕事を変える全体像 | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652199 |
| sk-c4-l02 | Google Workspace with Geminiの中核機能 | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652200 |
| sk-c4-l03 | Workspaceで組み立てるAIワークフロー | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652201 |
| sk-c4-l04 | 効果的なプロンプトの原則 | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652202 |
| sk-c4-l05 | ロールプロンプトで視点と文体を誘導する | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652203 |
| sk-c4-l06 | プロンプトチェーンで段階的に処理する | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652204 |

モジュール末クイズ（sk-c4-q1、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c4-q1-1 | Google Workspace with Geminiの主要機能と価値 | 再利用（gen-s2-019） | 1 | sk-c4-l02 |
| sk-c4-q1-2 | WorkspaceでのAIワークフローのユースケース判定 | 再利用（gen-s2-020） | 1 | sk-c4-l02, sk-c4-l03 |
| sk-c4-q1-3 | 効果的なプロンプトの原則 | 新規 | 2 | sk-c4-l04 |
| sk-c4-q1-4 | ロールプロンプトの使い方と効果 | 再利用（gen-s3-018） | 2 | sk-c4-l05 |
| sk-c4-q1-5 | プロンプトチェーンの構成と使いどころ | 新規 | 2 | sk-c4-l06 |

#### モジュール2：Prompting gen AI apps

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c4-l07 | Gemsでプロンプトを再利用する | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652206 |
| sk-c4-l08 | Gemsの仕組み：カスタム指示を持つ専用Gemini | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652207 |
| sk-c4-l09 | グラウンディングとRAGの基礎 | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652208 |
| sk-c4-l10 | NotebookLM：ソースに基づくリサーチ支援 | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652209 |
| sk-c4-l11 | NotebookLMの活用：調査、要約、音声解説 | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652210 |

モジュール末クイズ（sk-c4-q2、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c4-q2-1 | Gemsでプロンプトを再利用する仕組みと利点 | 再利用（gen-s2-015） | 1 | sk-c4-l07, sk-c4-l08 |
| sk-c4-q2-2 | Gemsの仕組み（カスタム指示）の理解 | 新規 | 2 | sk-c4-l08 |
| sk-c4-q2-3 | グラウンディングの目的 | 新規 | 1 | sk-c4-l09 |
| sk-c4-q2-4 | RAGの仕組みと応答品質への効果 | 再利用（gen-s3-008） | 2 | sk-c4-l09 |
| sk-c4-q2-5 | NotebookLMの適用場面 | 再利用（gen-s2-061） | 2 | sk-c4-l10, sk-c4-l11 |

#### モジュール3：Gemini for Google Cloud

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c4-l12 | Gemini for Google Cloud：開発と運用の支援 | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652212 |
| sk-c4-l13 | 開発現場でのGemini活用ユースケース | https://www.skills.google/paths/1951/course_templates/1266/html_bundles/652213 |

モジュール末クイズ（sk-c4-q3、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c4-q3-1 | Gemini for Google Cloudの対象ユーザーと主要機能 | 新規 | 1 | sk-c4-l12 |
| sk-c4-q3-2 | 開発ワークフローでのユースケース | 新規 | 2 | sk-c4-l12, sk-c4-l13 |
| sk-c4-q3-3 | Gemini for Google Workspaceとの違い | 新規 | 2 | sk-c4-l12 |
| sk-c4-q3-4 | Gemini for Google Cloud導入のビジネス価値 | 新規 | 2 | sk-c4-l12, sk-c4-l13 |
| sk-c4-q3-5 | 利用場面の判定（課題から機能への適合） | 新規 | 3 | sk-c4-l12, sk-c4-l13 |

### コース5：Gen AI Agents: Transform Your Organization（レッスン19本）

#### モジュール1：Modern agents

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c5-l01 | カスタムエージェントで業務課題に取り組む全体像 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686105 |
| sk-c5-l02 | エージェントの略史：ルールベースから生成AIエージェントへ | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686106 |

（このモジュールにクイズはない）

#### モジュール2：Building agents

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c5-l03 | エージェントにおけるモデルの役割と選択 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686107 |
| sk-c5-l04 | Googleの生成AI APIの使い分け | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686108 |
| sk-c5-l05 | サンプリングパラメータの調整：温度・top-p・トークン数 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686109 |
| sk-c5-l06 | 推論ループへのプロンプトの組み込み | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686110 |
| sk-c5-l07 | エージェント向けプロンプトエンジニアリング技法 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686111 |
| sk-c5-l08 | エージェントへのツール追加 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686112 |
| sk-c5-l09 | Googleのエージェントツール群 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686113 |
| sk-c5-l10 | エージェントからアプリケーションを構築する流れ | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686114 |

モジュール末クイズ（sk-c5-q1、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c5-q1-1 | エージェントにおけるモデルの役割 | 新規 | 2 | sk-c5-l03 |
| sk-c5-q1-2 | 生成AI APIの使い分け | 新規 | 2 | sk-c5-l04 |
| sk-c5-q1-3 | サンプリングパラメータ（温度等）の調整効果 | 再利用（gen-s3-037） | 2 | sk-c5-l05 |
| sk-c5-q1-4 | 推論ループとプロンプト設計の関係 | 再利用（gen-s3-021） | 2 | sk-c5-l06, sk-c5-l07 |
| sk-c5-q1-5 | ツール連携とGoogleのエージェントツール群の理解 | 再利用（gen-s2-052） | 2 | sk-c5-l08, sk-c5-l09 |

#### モジュール3：Enhancing the customer experience with agents

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c5-l11 | エージェントにおけるRAGとツールの組み合わせ | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686116 |
| sk-c5-l12 | RAGの実演：検索から生成までの流れ | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686117 |
| sk-c5-l13 | 検索エージェントの力：Agent Searchによる企業内検索 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686118 |
| sk-c5-l14 | ユースケース：Agent Searchによる購買体験の改善 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686119 |
| sk-c5-l15 | 顧客エンゲージメント向け生成AI：Customer Engagement Suite | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686120 |
| sk-c5-l16 | ユースケース：Customer Experience Agent Studioによる会話エージェント構築 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686121 |
| sk-c5-l17 | 自分でエージェントを構築する手順 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686122 |
| sk-c5-l18 | Gemini Enterpriseアプリの活用 | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686123 |

（このモジュールにクイズはない）

#### モジュール4：Strategy: Planning ahead

| レッスン | タイトル | 原典リンク |
|---|---|---|
| sk-c5-l19 | 戦略：AI統合の計画と変革のリード | https://www.skills.google/paths/1951/course_templates/1267/html_bundles/686124 |

モジュール末クイズ（sk-c5-q2、5問）：

| 問題 | 出題対象 | 区分 | レベル | 対応レッスン |
|---|---|---|---|---|
| sk-c5-q2-1 | AI統合の戦略立案の要点 | 再利用（gen-s4-005） | 2 | sk-c5-l19 |
| sk-c5-q2-2 | 組織への影響の見極め | 再利用（gen-s4-009） | 2 | sk-c5-l19 |
| sk-c5-q2-3 | AIソリューションに伴う変革計画 | 再利用（gen-s4-034） | 2 | sk-c5-l19 |
| sk-c5-q2-4 | イノベーション文化の醸成とリーダーの役割 | 新規 | 2 | sk-c5-l19 |
| sk-c5-q2-5 | 顧客体験エージェントの組織展開計画への反映 | 新規 | 3 | sk-c5-l15, sk-c5-l19 |

## 集計

- レッスン：70本（コース別 13／12／13／13／19）
- クイズ：14本・70問（全モジュール末クイズをカバー）
- 問題の内訳：新規作成 46問／既存バンクから再利用 24問
- 再利用したバンク問題ID：gen-s1-063、gen-s1-005、gen-s1-001、gen-s1-021、gen-s3-006、gen-s1-031、gen-s3-012、gen-s4-014、gen-s4-015、gen-s4-028、gen-s1-061、gen-s1-060、gen-s2-019、gen-s2-020、gen-s3-018、gen-s2-015、gen-s3-008、gen-s2-061、gen-s3-037、gen-s3-021、gen-s2-052、gen-s4-005、gen-s4-009、gen-s4-034

## 既存バンクの処遇（パス構造へ取り込まなかった内容）

現行バンクは問題235問・レッスン10本・用語107語である（設計資料時点の240問・110語から、範囲逸脱候補の問題5問〈gen-s1-014／015／016／017／019〉と言語3語〈Lyria／過学習／蒸留〉は既に除去済みであり、現行バンクには存在しない。この確定済みの処遇とステージング内容に矛盾はない）。

| 区分 | 件数 | 処遇 |
|---|---|---|
| バンク問題のうちパス・クイズへ再利用 | 24問 | クイズ問題として複写を配置（原典はバンク側にも残る。下記の共存方針を参照） |
| バンク問題のうち未収載 | 211問 | バンクに残置し、演習／模試プールとして継続使用する |
| 既存レッスン10本 | 10本 | ステージングには取り込まない。70レッスンがパス順の正本となり、既存10本は統合フェーズで廃止または補助教材化を判断する |
| 既存用語107語 | 107語 | 本ステージングの対象外。用語集は現行のまま維持し、パス再構成に合わせた棚卸しは統合フェーズの課題とする |

## 共存方針（提案）

GenAI Leader モードは、パス構造の学習トラック（レッスン70本＋モジュール末クイズ70問）を新規に追加し、既存バンク235問は演習・模試（90分／55問）の出題プールとしてそのまま残す二層構成とする。クイズはレッスン直後の理解確認、バンクは試験形式の総合演習という役割分担であり、両者は出題対象範囲（パス＋公式試験ガイド）を共有するため内容の重複は欠陥ではなく反復学習として扱う。

## 衝突・留意事項

- 再利用した gen-s2-052（→ sk-c5-q1-5）は、Phase 4 監査で「第2の選択肢も擁護し得る」と解題者注記が付いた8件のうちの1件である。不一致ではないため再利用は成立するが、実受験データによる事後検証の対象として引き続き記録する。
- 再利用24問はバンクとクイズの両方に存在する二重在籍となる。統合フェーズでは、クイズ側を正としてバンク側の同一問題を演習プールから外すか、重複を許容するかを決める必要がある（本ステージングでは判断を保留し、データ上は reuseFrom で追跡可能にしてある）。
- 既存レッスン10本と新レッスン70本は粒度と順序が異なるため、単純な差し替えではなく統合フェーズでの表示設計（コース選択画面の追加等）を要する。
- コース5の Skills 表示所要時間は設計資料時点で未確認のままであり、レッスンデータにも含めていない。
