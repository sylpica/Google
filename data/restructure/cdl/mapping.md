# CDL Skillsパス再構成マッピング（2026-12-05）

正本データ：`data/restructure/cdl/lessons.json`（70件）、`data/restructure/cdl/questions.json`（75件）。設計正本は `docs/Skillsモード設計資料CDL（2026-12-04）.md`（パス9、6コース・64レッスン＋6まとめ・15クイズ×設計5問）。

## 全体集計

| 区分 | 合計 | 再利用 | 新規 |
|---|---|---|---|
| レッスン（まとめ6件を含む） | 70 | 12 | 58 |
| クイズ問題 | 75 | 71 | 4 |

- 再利用レッスンは既存バンクのレッスン12件全件を配置した（`sourceLessonId` で対応付け、本文と keyPoints はバンクと完全一致。meta は当該スロットのキー概念に合わせた keyTerms を追加した拡張版）。
- 再利用問題71件は Phase 4 改修済みバンク（`data/cdl-questions.json`）から `sourceQuestionId` で対応付け、問題文・選択肢・正解・解説・複数選択フラグの全てがバンクと完全一致することを機械照合した。
- 新規問題4件はいずれも出典2件以上と近傍概念プール群を保持する。
- 難易度分布（75件）：レベル1＝12、レベル2＝61、レベル3＝2。

## コース1：Digital Transformation with Google Cloud

| # | レッスンID | 種別 | タイトル（英） | 由来 | Skills URL |
|---|---|---|---|---|---|
| 1 | skd-c1-l01 | lesson | Cloud Digital Leader | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642763 |
| 2 | skd-c1-l02 | lesson | Welcome | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642764 |
| 3 | skd-c1-l03 | lesson | What is a digital transformation? | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642765 |
| 4 | skd-c1-l04 | lesson | The cloud landscape | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642766 |
| 5 | skd-c1-l05 | lesson | Cloud deployment strategies | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642767 |
| 6 | skd-c1-l06 | lesson | The benefits of cloud computing | 再利用（cdl-lesson-s1-1） | https://www.skills.google/paths/9/course_templates/266/documents/642768 |
| 7 | skd-c1-l07 | lesson | Challenges that lead to digital transformation | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642769 |
| 8 | skd-c1-l08 | lesson | Fundamental cloud concepts | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642771 |
| 9 | skd-c1-l09 | lesson | Google's global network infrastructure | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642772 |
| 10 | skd-c1-l10 | lesson | Cloud computing service models | 再利用（cdl-lesson-s1-2） | https://www.skills.google/paths/9/course_templates/266/documents/642773 |
| 11 | skd-c1-l11 | lesson | The shared responsibility model | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642774 |
| 12 | skd-c1-l12 | summary | Course summary | 新規 | https://www.skills.google/paths/9/course_templates/266/documents/642776 |

### クイズ skd-c1-q1（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c1-q1-1 | デジタルトランスフォーメーションの定義 | skd-c1-l03 | 再利用（cdl-s1-004） | 2 |
| 2 | skd-c1-q1-2 | クラウドコンピューティングの利点（拡張性・俊敏性等） | skd-c1-l06 | 再利用（cdl-s1-007） | 2 |
| 3 | skd-c1-q1-3 | 導入形態（パブリック/プライベート/ハイブリッド/マルチクラウド）の使い分け | skd-c1-l05 | 再利用（cdl-s1-026） | 2 |
| 4 | skd-c1-q1-4 | 変革の動機と障壁の特定 | skd-c1-l07 | 再利用（cdl-s1-017） | 2 |
| 5 | skd-c1-q1-5 | クラウドの全体像（用語の正確な理解） | skd-c1-l04 | 再利用（cdl-s1-001） | 2 |

### クイズ skd-c1-q2（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c1-q2-1 | 基礎概念（リージョン/ゾーン、レイテンシ等）の理解 | skd-c1-l08 | 再利用（cdl-s1-033） | 2 |
| 2 | skd-c1-q2-2 | Googleのグローバルネットワークの特徴 | skd-c1-l09 | 再利用（cdl-s1-024） | 1 |
| 3 | skd-c1-q2-3 | IaaS/PaaS/SaaSの違いと管理範囲 | skd-c1-l10 | 再利用（cdl-s1-039） | 2 |
| 4 | skd-c1-q2-4 | 責任共有モデルにおける分界 | skd-c1-l11 | 再利用（cdl-s1-049） | 2 |
| 5 | skd-c1-q2-5 | 概念の適用判定（要件→モデル選択） | skd-c1-l10, skd-c1-l11 | 再利用（cdl-s1-047） | 2 |

## コース2：Exploring Data Transformation with Google Cloud

| # | レッスンID | 種別 | タイトル（英） | 由来 | Skills URL |
|---|---|---|---|---|---|
| 1 | skd-c2-l01 | lesson | Welcome | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642677 |
| 2 | skd-c2-l02 | lesson | Unlocking business value from data | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642678 |
| 3 | skd-c2-l03 | lesson | Data management concepts | 再利用（cdl-lesson-s2-1） | https://www.skills.google/paths/9/course_templates/267/documents/642679 |
| 4 | skd-c2-l04 | lesson | Data supply chain | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642680 |
| 5 | skd-c2-l05 | lesson | Google Cloud data management solutions | 再利用（cdl-lesson-s2-2） | https://www.skills.google/paths/9/course_templates/267/documents/642682 |
| 6 | skd-c2-l06 | lesson | Unstructured data storage | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642683 |
| 7 | skd-c2-l07 | lesson | Structured data storage | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642684 |
| 8 | skd-c2-l08 | lesson | Semistructured data storage | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642685 |
| 9 | skd-c2-l09 | lesson | Choosing the right storage product | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642686 |
| 10 | skd-c2-l10 | lesson | Database migration and modernization | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642687 |
| 11 | skd-c2-l11 | lesson | Making data useful and accessible | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642689 |
| 12 | skd-c2-l12 | lesson | Business intelligence and insights using Looker | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642690 |
| 13 | skd-c2-l13 | lesson | Streaming analytics | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642691 |
| 14 | skd-c2-l14 | summary | Course summary | 新規 | https://www.skills.google/paths/9/course_templates/267/documents/642693 |

### クイズ skd-c2-q1（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c2-q1-1 | データがビジネス価値・競争優位を生む理由 | skd-c2-l02 | 再利用（cdl-s2-002） | 1 |
| 2 | skd-c2-q1-2 | データ管理の基本概念（DB/ウェアハウス/レイクの違い） | skd-c2-l03 | 再利用（cdl-s2-001） | 2 |
| 3 | skd-c2-q1-3 | データの種類（構造化/非構造化/半構造化・パーティ区分） | skd-c2-l03 | 再利用（cdl-s2-005） | 2 |
| 4 | skd-c2-q1-4 | データサプライチェーンの段階 | skd-c2-l04 | 再利用（cdl-s2-007） | 2 |
| 5 | skd-c2-q1-5 | データガバナンスの目的 | skd-c2-l03 | 再利用（cdl-s2-009） | 2 |

### クイズ skd-c2-q2（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c2-q2-1 | 非構造化データの保存先とストレージクラス | skd-c2-l06 | 再利用（cdl-s2-021） | 2 |
| 2 | skd-c2-q2-2 | 構造化データ向け製品（Cloud SQL/Spanner/AlloyDB）の使い分け | skd-c2-l07 | 再利用（cdl-s2-016） | 2 |
| 3 | skd-c2-q2-3 | 半構造化データ向け製品（Firestore/Bigtable）の使い分け | skd-c2-l08 | 再利用（cdl-s2-018） | 2 |
| 4 | skd-c2-q2-4 | 要件に対するストレージ製品の選定 | skd-c2-l09 | 再利用（cdl-s2-028） | 3 |
| 5 | skd-c2-q2-5 | データベース移行・モダナイズの観点 | skd-c2-l10 | 再利用（cdl-s2-027） | 2 |

### クイズ skd-c2-q3（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c2-q3-1 | データを使いやすくアクセス可能にする考え方 | skd-c2-l11 | 再利用（cdl-s2-036） | 2 |
| 2 | skd-c2-q3-2 | Lookerの役割とBIの価値 | skd-c2-l12 | 再利用（cdl-s2-043） | 2 |
| 3 | skd-c2-q3-3 | ストリーミング分析の仕組みと適用場面 | skd-c2-l13 | 再利用（cdl-s2-037） | 2 |
| 4 | skd-c2-q3-4 | バッチ分析とストリーミング分析の使い分け | skd-c2-l13 | 再利用（cdl-s2-042） | 2 |
| 5 | skd-c2-q3-5 | データ民主化の意味 | skd-c2-l11 | 再利用（cdl-s2-035） | 2 |

## コース3：Innovating with Google Cloud Artificial Intelligence

| # | レッスンID | 種別 | タイトル（英） | 由来 | Skills URL |
|---|---|---|---|---|---|
| 1 | skd-c3-l01 | lesson | Innovating with Google Cloud Artificial Intelligence | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642750 |
| 2 | skd-c3-l02 | lesson | The landscape of artificial intelligence | 再利用（cdl-lesson-s3-1） | https://www.skills.google/paths/9/course_templates/946/documents/642751 |
| 3 | skd-c3-l03 | lesson | Agentic AI | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642752 |
| 4 | skd-c3-l04 | lesson | The business value of AI and ML | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642753 |
| 5 | skd-c3-l05 | lesson | Laying the foundation for successful ML | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642754 |
| 6 | skd-c3-l06 | lesson | Google Cloud's AI and ML solutions | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642756 |
| 7 | skd-c3-l07 | lesson | Four paths to build ML models | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642757 |
| 8 | skd-c3-l08 | lesson | Google's AI Hypercomputer | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642758 |
| 9 | skd-c3-l09 | lesson | Considerations when selecting Google Cloud AI/ML solutions | 再利用（cdl-lesson-s3-2） | https://www.skills.google/paths/9/course_templates/946/documents/642759 |
| 10 | skd-c3-l10 | summary | Course summary | 新規 | https://www.skills.google/paths/9/course_templates/946/documents/642761 |

### クイズ skd-c3-q1（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c3-q1-1 | AI・ML・生成AIの定義と関係 | skd-c3-l02 | 再利用（cdl-s3-001） | 2 |
| 2 | skd-c3-q1-2 | エージェンティックAIの活用例の判定 | skd-c3-l03 | 再利用（cdl-s3-007） | 2 |
| 3 | skd-c3-q1-3 | AI/MLがビジネス価値を生む場面 | skd-c3-l04 | 再利用（cdl-s3-018） | 2 |
| 4 | skd-c3-q1-4 | データ品質6次元の理解 | skd-c3-l05 | 再利用（cdl-s3-006） | 2 |
| 5 | skd-c3-q1-5 | ML成功の基盤（データ・責任あるAI） | skd-c3-l05 | 再利用（cdl-s3-029） | 2 |

### クイズ skd-c3-q2（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c3-q2-1 | Google CloudのAI/MLソリューションの全体像 | skd-c3-l06 | 再利用（cdl-s3-016） | 1 |
| 2 | skd-c3-q2-2 | モデル構築の4つの道と事前構築API/カスタムの使い分け | skd-c3-l07 | 再利用（cdl-s3-031） | 2 |
| 3 | skd-c3-q2-3 | AI Hypercomputer（GPU/TPU）の価値 | skd-c3-l08 | 再利用（cdl-s3-048） | 1 |
| 4 | skd-c3-q2-4 | AIソリューション選定時の戦略的観点 | skd-c3-l09 | 再利用（cdl-s3-028） | 2 |
| 5 | skd-c3-q2-5 | 要件に対するAI製品の適合判定 | skd-c3-l06, skd-c3-l09 | 再利用（cdl-s3-050） | 2 |

## コース4：Modernize Infrastructure and Applications with Google Cloud

| # | レッスンID | 種別 | タイトル（英） | 由来 | Skills URL |
|---|---|---|---|---|---|
| 1 | skd-c4-l01 | lesson | Modernize Infrastructure and Applications with Google Cloud | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643066 |
| 2 | skd-c4-l02 | lesson | Unlocking the value of the cloud | 再利用（cdl-lesson-s4-1） | https://www.skills.google/paths/9/course_templates/265/documents/643067 |
| 3 | skd-c4-l03 | lesson | Modernizing infrastructure in the cloud | 再利用（cdl-lesson-s4-2） | https://www.skills.google/paths/9/course_templates/265/documents/643069 |
| 4 | skd-c4-l04 | lesson | Virtualization | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643070 |
| 5 | skd-c4-l05 | lesson | Modern cloud computing models | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643071 |
| 6 | skd-c4-l06 | lesson | Hybrid and multicloud management | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643072 |
| 7 | skd-c4-l07 | lesson | Modernizing apps in the cloud | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643074 |
| 8 | skd-c4-l08 | lesson | Modern architectures and migration paths | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643075 |
| 9 | skd-c4-l09 | lesson | Application programming interfaces (APIs) | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643076 |
| 10 | skd-c4-l10 | summary | Course summary | 新規 | https://www.skills.google/paths/9/course_templates/265/documents/643078 |

### クイズ skd-c4-q1（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c4-q1-1 | モダナイゼーションが必要になる背景（オンプレミスの限界） | skd-c4-l01, skd-c4-l02 | 新規 | 2 |
| 2 | skd-c4-q1-2 | 移行の基本用語（ワークロード等） | skd-c4-l02 | 再利用（cdl-s4-001） | 1 |
| 3 | skd-c4-q1-3 | ディスカバリとアセスメントの目的 | skd-c4-l02 | 再利用（cdl-s4-002） | 2 |
| 4 | skd-c4-q1-4 | 移行戦略（retire/retain/rehost等）の判別 | skd-c4-l02 | 再利用（cdl-s4-018） | 2 |
| 5 | skd-c4-q1-5 | クラウド移行で得られる価値 | skd-c4-l02 | 再利用（cdl-s4-023） | 2 |

### クイズ skd-c4-q2（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c4-q2-1 | コンピュート選択肢（VM/コンテナ/サーバーレス）の使い分け | skd-c4-l03, skd-c4-l05 | 再利用（cdl-s4-040） | 2 |
| 2 | skd-c4-q2-2 | 仮想化の仕組みと価値 | skd-c4-l04 | 再利用（cdl-s4-009） | 2 |
| 3 | skd-c4-q2-3 | コンテナ・Kubernetes・サーバーレスの特徴 | skd-c4-l05 | 再利用（cdl-s4-010） | 2 |
| 4 | skd-c4-q2-4 | ハイブリッド・マルチクラウド管理の考え方 | skd-c4-l06 | 再利用（cdl-s4-033） | 2 |
| 5 | skd-c4-q2-5 | オートスケーリング・負荷分散の価値 | skd-c4-l05 | 再利用（cdl-s4-015） | 2 |

### クイズ skd-c4-q3（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c4-q3-1 | モノリスとマイクロサービスの違い | skd-c4-l07 | 再利用（cdl-s4-011） | 2 |
| 2 | skd-c4-q3-2 | モダンなアーキテクチャがもたらす価値 | skd-c4-l08 | 再利用（cdl-s4-020） | 2 |
| 3 | skd-c4-q3-3 | 移行パスの選択 | skd-c4-l08 | 再利用（cdl-s4-039） | 2 |
| 4 | skd-c4-q3-4 | APIの定義とビジネス価値 | skd-c4-l09 | 再利用（cdl-s4-041） | 1 |
| 5 | skd-c4-q3-5 | APIの公開・製品化によるビジネス機会 | skd-c4-l09 | 再利用（cdl-s4-043） | 2 |

## コース5：Trust and Security with Google Cloud

| # | レッスンID | 種別 | タイトル（英） | 由来 | Skills URL |
|---|---|---|---|---|---|
| 1 | skd-c5-l01 | lesson | Trust and security with Google Cloud | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642436 |
| 2 | skd-c5-l02 | lesson | Key security terms and concepts | 再利用（cdl-lesson-s5-1） | https://www.skills.google/paths/9/course_templates/945/documents/642437 |
| 3 | skd-c5-l03 | lesson | Cloud security components | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642438 |
| 4 | skd-c5-l04 | lesson | Identity | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642439 |
| 5 | skd-c5-l05 | lesson | Google's secure-by-design cloud platform | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642440 |
| 6 | skd-c5-l06 | lesson | Google's trusted infrastructure | 再利用（cdl-lesson-s5-2） | https://www.skills.google/paths/9/course_templates/945/documents/642442 |
| 7 | skd-c5-l07 | lesson | Data centers | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642443 |
| 8 | skd-c5-l08 | lesson | Secure storage | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642444 |
| 9 | skd-c5-l09 | lesson | Network protection and threat detection | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642445 |
| 10 | skd-c5-l10 | lesson | Cybersecurity threats | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642446 |
| 11 | skd-c5-l11 | lesson | Google's AI security offerings | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642447 |
| 12 | skd-c5-l12 | lesson | Google Cloud's trust principles and compliance | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642449 |
| 13 | skd-c5-l13 | lesson | Trust principles and transparency reports | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642450 |
| 14 | skd-c5-l14 | lesson | Data residency and compliance | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642451 |
| 15 | skd-c5-l15 | summary | Course summary | 新規 | https://www.skills.google/paths/9/course_templates/945/documents/642453 |

### クイズ skd-c5-q1（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c5-q1-1 | セキュリティ基礎用語（脅威の種類・CIA） | skd-c5-l02 | 再利用（cdl-s5-001） | 2 |
| 2 | skd-c5-q1-2 | 暗号化の状態（保存中/転送中/使用中）と保護 | skd-c5-l02 | 再利用（cdl-s5-012） | 2 |
| 3 | skd-c5-q1-3 | 認証・認可・監査とMFAの区別 | skd-c5-l04 | 再利用（cdl-s5-017） | 2 |
| 4 | skd-c5-q1-4 | 最小権限・ゼロトラストの考え方 | skd-c5-l02, skd-c5-l04 | 再利用（cdl-s5-013） | 2 |
| 5 | skd-c5-q1-5 | secure-by-design／security by default の意味 | skd-c5-l05 | 再利用（cdl-s5-054） | 1 |

### クイズ skd-c5-q2（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c5-q2-1 | 多層防御の基本的な考え方 | skd-c5-l06 | 再利用（cdl-s5-039） | 2 |
| 2 | skd-c5-q2-2 | データセンターの物理的防御 | skd-c5-l07 | 新規 | 1 |
| 3 | skd-c5-q2-3 | 保存データの保護（暗号化） | skd-c5-l08 | 再利用（cdl-s5-015） | 1 |
| 4 | skd-c5-q2-4 | ネットワーク保護と脅威検出の製品対応 | skd-c5-l09 | 再利用（cdl-s5-033） | 1 |
| 5 | skd-c5-q2-5 | 脅威の種類とAIセキュリティ製品（Model Armor等） | skd-c5-l10, skd-c5-l11 | 再利用（cdl-s5-049） | 1 |

### クイズ skd-c5-q3（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c5-q3-1 | Google Cloudの信頼原則 | skd-c5-l12 | 新規 | 2 |
| 2 | skd-c5-q3-2 | 透明性レポートと第三者監査の役割 | skd-c5-l13 | 再利用（cdl-s5-046） | 2 |
| 3 | skd-c5-q3-3 | データレジデンシーの考え方 | skd-c5-l14 | 再利用（cdl-s5-050） | 2 |
| 4 | skd-c5-q3-4 | コンプライアンス対応で求められること | skd-c5-l12, skd-c5-l14 | 再利用（cdl-s5-032） | 2 |
| 5 | skd-c5-q3-5 | 信頼の獲得（透明性・主権）の判定 | skd-c5-l12, skd-c5-l13, skd-c5-l14 | 新規 | 3 |

## コース6：Scaling with Google Cloud Operations

| # | レッスンID | 種別 | タイトル（英） | 由来 | Skills URL |
|---|---|---|---|---|---|
| 1 | skd-c6-l01 | lesson | Scaling with Google Cloud Operations | 新規 | https://www.skills.google/paths/9/course_templates/271/documents/642665 |
| 2 | skd-c6-l02 | lesson | Total cost of ownership | 新規 | https://www.skills.google/paths/9/course_templates/271/documents/642666 |
| 3 | skd-c6-l03 | lesson | Fundamentals of cloud cost management | 再利用（cdl-lesson-s6-1） | https://www.skills.google/paths/9/course_templates/271/documents/642667 |
| 4 | skd-c6-l04 | lesson | Controlling access | 新規 | https://www.skills.google/paths/9/course_templates/271/documents/642668 |
| 5 | skd-c6-l05 | lesson | Controlling cloud consumption | 新規 | https://www.skills.google/paths/9/course_templates/271/documents/642669 |
| 6 | skd-c6-l06 | lesson | Operational excellence and reliability at scale | 新規 | https://www.skills.google/paths/9/course_templates/271/documents/642671 |
| 7 | skd-c6-l07 | lesson | Fundamentals of cloud reliability | 再利用（cdl-lesson-s6-2） | https://www.skills.google/paths/9/course_templates/271/documents/642672 |
| 8 | skd-c6-l08 | lesson | Designing resilient infrastructure and processes | 新規 | https://www.skills.google/paths/9/course_templates/271/documents/642673 |
| 9 | skd-c6-l09 | summary | Course summary | 新規 | https://www.skills.google/paths/9/course_templates/271/documents/642675 |

### クイズ skd-c6-q1（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c6-q1-1 | CapExからOpExへの転換とTCOの考え方 | skd-c6-l02 | 再利用（cdl-s6-001） | 2 |
| 2 | skd-c6-q1-2 | コスト管理の基礎（予算・請求・タグ付け） | skd-c6-l03 | 再利用（cdl-s6-004） | 2 |
| 3 | skd-c6-q1-3 | リソース階層とアクセス制御 | skd-c6-l04 | 再利用（cdl-s6-010） | 2 |
| 4 | skd-c6-q1-4 | 消費の制御（クォータ・予算閾値） | skd-c6-l05 | 再利用（cdl-s6-025） | 2 |
| 5 | skd-c6-q1-5 | コスト最適化の手段（Spot VM等）の判定 | skd-c6-l05 | 再利用（cdl-s6-019） | 2 |

### クイズ skd-c6-q2（5問）

| # | 問題ID | 出題対象 | 対応レッスン | 由来 | レベル |
|---|---|---|---|---|---|
| 1 | skd-c6-q2-1 | 運用エクセレンスの考え方 | skd-c6-l06 | 再利用（cdl-s6-036） | 2 |
| 2 | skd-c6-q2-2 | 信頼性の定義と高可用性 | skd-c6-l06, skd-c6-l07 | 再利用（cdl-s6-037） | 2 |
| 3 | skd-c6-q2-3 | オブザーバビリティツールの使い分け（Monitoring/Logging/Trace/Error Reporting） | skd-c6-l07 | 再利用（cdl-s6-026） | 2 |
| 4 | skd-c6-q2-4 | ゴールデンシグナル・SLI/SLO/SLAの理解 | skd-c6-l07 | 再利用（cdl-s6-049） | 2 |
| 5 | skd-c6-q2-5 | 回復性設計（冗長化・複製・バックアップ） | skd-c6-l08 | 再利用（cdl-s6-042） | 1 |

## 既存バンクの未配置アイテムの扱い

- 問題：既存バンク304問のうち233問はコースクイズに配置しなかった（セクション別内訳：S1＝40、S2＝35、S3＝40、S4＝36、S5＝42、S6＝40）。これらは削除対象ではない。コースクイズはパス順の学習確認用であり、試験対策の演習・模試は引き続きバンク全体を使う。
- レッスン：既存バンクのレッスン12件は全件を配置した。未配置は0件。
- 用語：本ステージングの対象外。用語集429件の扱いは現行モードのまま維持する。

## 304問バンクとの併存案

Skillsパスモード（レッスン70件＋コースクイズ75問）は学習の道筋専用とし、既存の304問バンクは試験対策の演習・模試専用として併存させる。両者は置き換え関係ではなく、クイズ75問はバンクと ID 対応（`sourceQuestionId`）を保持したまま参照する。
