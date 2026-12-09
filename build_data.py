#!/usr/bin/env python3
"""Generate data.js (window.APP_DATA) + manifest.webmanifest from ../data/*.json

5モード対応（cdl / genai / nlm / gcloud / all）。
nlm / gcloud のコンテンツJSON（<mode>-questions.json 等）が存在すれば取り込み、
無ければ空配列で取り込む（コンテンツ完成後に再実行すれば自動で反映される）。
data/<mode>-meta.json があれば meta（名称・セクション名・ノートURL等）を上書きできる。
all（全部統合）は上記4モードの全コンテンツを合成して生成する（セクションidに出典を前置）。
"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT.parent / "data"

def load(name, default=None):
    p = DATA / name
    if not p.exists():
        return default
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"WARN: {name} is not valid JSON yet ({e}); treating as empty")
        return default

MODES = {
    "cdl": {
        "label": "Cloud Digital Leader",
        "short": "CDL",
        "notebookUrl": "https://notebook.google.com/notebook/ac54bc5a-2739-4340-8917-7f9abe0fe5fd",
        "sections": {
            "S1": "デジタルトランスフォーメーション",
            "S2": "データトランスフォーメーション",
            "S3": "AIによるイノベーション",
            "S4": "インフラとアプリのモダナイゼーション",
            "S5": "信頼とセキュリティ",
            "S6": "オペレーションによるスケーリング",
        },
        "mockDistribution": {"S1": 10, "S2": 10, "S3": 10, "S4": 10, "S5": 10, "S6": 5},
    },
    "genai": {
        "label": "Generative AI Leader",
        "short": "GenAI Leader",
        "notebookUrl": "https://notebook.google.com/notebook/ae2692e1-9a28-41bf-ade0-4486042907f1",
        "sections": {
            "S1": "生成AIの基礎",
            "S2": "Google Cloudの生成AIサービス",
            "S3": "モデル出力を改善する手法",
            "S4": "ビジネス戦略",
        },
        "mockDistribution": {"S1": 17, "S2": 19, "S3": 11, "S4": 8},
    },
    "nlm": {
        "label": "Gemini Notebook（NotebookLM）・Studio",
        "short": "Gemini Notebook",
        "notebookUrl": "https://notebook.google.com/notebook/06c14d27-da20-4e01-9f8f-f00a23f3398a",
        "sections": {},
        # mockDistribution なし → アプリ側で「総合テスト（30問・時間制限なし）」として扱う
    },
    "gcloud": {
        "label": "Google Cloud",
        "short": "Google Cloud",
        "notebookUrl": "https://notebook.google.com/notebook/686063fc-049a-40a3-8712-08364b575a68",
        "sections": {},
        # mockDistribution なし → アプリ側で「総合テスト（30問・時間制限なし）」として扱う
    },
}

payload = {"meta": {}, }
for mode_id, meta in MODES.items():
    questions = load(f"{mode_id}-questions.json", []) or []
    terms = load(f"{mode_id}-terms.json", []) or []
    lessons = load(f"{mode_id}-lessons.json", []) or []
    m = dict(meta)
    # data/<mode>-meta.json があれば上書き（セクション名などの正式定義はコンテンツ側で持てる）
    override = load(f"{mode_id}-meta.json")
    if override:
        for k, v in override.items():
            if k == "sections" and isinstance(v, dict):
                merged = dict(m.get("sections") or {})
                merged.update(v)
                m["sections"] = merged
            else:
                m[k] = v
    if not m.get("sections"):
        # コンテンツからセクションキーを自動収集（名称はキーそのものを仮表示）
        secs = {}
        for item in list(questions) + list(terms) + list(lessons):
            s = item.get("section")
            if s and s not in secs:
                secs[s] = s
        m["sections"] = secs
    payload["meta"][mode_id] = m
    payload[mode_id] = {"questions": questions, "terms": terms, "lessons": lessons}
    # コースクイズ（Skillsパス再構成）: data/<mode>-quizzes.json があれば取り込む。
    # questionIds はバンク問題への参照（再利用はバンクID、新規は quizOnly でバンクへ追加済みのID）。
    quizzes = load(f"{mode_id}-quizzes.json")
    if quizzes:
        payload[mode_id]["quizzes"] = quizzes

# ---- all（全部統合）: 4モードの全コンテンツを合成 ----
# セクション名の補完（nlm / gcloud は meta 側で正式名を持たないため、コンテンツ定義の名称を使う）
SECTION_NAME_FALLBACK = {
    "nlm": {"S1": "基礎とソース", "S2": "チャットと分析", "S3": "Studio素材", "S4": "共有と活用", "S5": "Deep Research と調査ワークフロー", "S6": "Gemini アプリ・Workspace 連携", "S7": "Studio 拡張形式と表現設計", "S8": "組織利用と検証の作法"},
    "gcloud": {"S1": "全体像と基本概念", "S2": "コンピュートとアプリ", "S3": "データとAI", "S4": "運用・セキュリティ・料金", "S5": "アーキテクチャ設計の考え方", "S6": "データ活用の広がり", "S7": "ML の本番運用と評価", "S8": "信頼性とセキュリティ運用"},
}
SOURCE_ORDER = ["cdl", "genai", "nlm", "gcloud"]
all_sections = {}
all_questions, all_terms, all_lessons = [], [], []
# 用語名の重複（モード間で同名）を数え、all では出典を付けて一意化する（カード学習のキーが用語名のため）
term_name_counts = {}
for src in SOURCE_ORDER:
    for t in payload[src]["terms"]:
        term_name_counts[t["term"]] = term_name_counts.get(t["term"], 0) + 1
for src in SOURCE_ORDER:
    src_meta = payload["meta"][src]
    src_short = src_meta.get("short") or src
    name_map = dict(SECTION_NAME_FALLBACK.get(src, {}))
    for k, v in (src_meta.get("sections") or {}).items():
        if v and v != k:
            name_map[k] = v
    def remap(item, is_term=False):
        it = dict(item)
        orig = it.get("section")
        if orig:
            new_sec = f"{src}-{str(orig).lower()}"
            if new_sec not in all_sections:
                # パス再構成レッスンはコース名を見出しにする
                nm = it.get("courseTitle") or name_map.get(orig, orig)
                all_sections[new_sec] = f"{src_short}：{nm}"
            it["section"] = new_sec
        if is_term and term_name_counts.get(it.get("term"), 0) > 1:
            # 出典付記の短縮名（nlm の short は製品名そのものなので NLM と略す）
            tag = "NLM" if src == "nlm" else src_short
            it["term"] = f"{it['term']}（{tag}）"
        return it
    # quizOnly（コースクイズ専用問題）は全部統合の演習・総合テスト抽選へ混ぜない
    all_questions += [remap(q) for q in payload[src]["questions"] if not q.get("quizOnly")]
    all_terms += [remap(t, is_term=True) for t in payload[src]["terms"]]
    all_lessons += [remap(l) for l in payload[src]["lessons"]]
payload["meta"]["all"] = {
    "label": "全部統合",
    "short": "全部統合",
    "notebookUrl": "https://notebook.google.com/notebook/5bff4f1f-c6a3-4e8d-b0f2-6592437b64ff",
    "sections": all_sections,
    # mockDistribution なし → 総合テスト。mockTotal で nlm/gcloud の30問と差別化（55問・制限時間なし）
    "mockTotal": 55,
}
payload["all"] = {"questions": all_questions, "terms": all_terms, "lessons": all_lessons}

js = "window.APP_DATA=" + json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + ";\n"
(ROOT / "data.js").write_text(js, encoding="utf-8")

manifest = {
    "name": "Google Cloud 資格学習マスター",
    "short_name": "GC学習",
    "description": "Cloud Digital Leader / Generative AI Leader 学習アプリ",
    "lang": "ja", "start_url": "./index.html", "scope": "./",
    "display": "standalone", "background_color": "#ffffff", "theme_color": "#1a73e8",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        {"src": "icon-1024.png", "sizes": "1024x1024", "type": "image/png"},
    ],
}
(ROOT / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print("data.js bytes:", len(js.encode()))
print("counts:", {k: {kk: len(vv) for kk, vv in v.items()} for k, v in payload.items() if k != "meta"})
print("modes:", list(payload["meta"].keys()))
