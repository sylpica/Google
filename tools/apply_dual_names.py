#!/usr/bin/env python3
"""新旧サービス名称の併記スイープ（ユーザー指示 2026-12-09）。

方針: 旧名称・新名称のどちらが現れても「新名称（旧名称）」の形に統一する。
- 旧名称 → 新名称（旧名称）
- 新名称（単独）→ 新名称（旧名称）
- 短縮形 Agent Platform → Agent Platform（Vertex AI）
- 既に併記済みの箇所、（旧…）の括弧内、「旧○○」という言及自体は保護して二重化しない。
- 用語の見出し（term）は識別子として新名称のみに置き換える（定義文側で併記する）。
不変条件: 質問の answer / multi / level / section / 選択肢数は変更しない。
"""
import json, re, sys, glob, collections, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRY = "--dry-run" in sys.argv

# (旧名称, 新名称, 併記ラベルに使う旧名称表記)
PAIRS = [
    ("Vertex AI Studio", "Agent Studio", "Vertex AI Studio"),
    ("Vertex AI Search", "Agent Search", "Vertex AI Search"),
    ("Vertex AI", "Gemini Enterprise Agent Platform", "Vertex AI"),
    ("Google Agentspace", "Gemini Enterprise", "Google Agentspace"),
    ("Agentspace", "Gemini Enterprise", "Google Agentspace"),
    ("NotebookLM", "Gemini Notebook", "NotebookLM"),
    ("Cloud Functions", "Cloud Run functions", "Cloud Functions"),
    ("Dataproc", "Managed Service for Apache Spark", "Dataproc"),
]
# 見出し用語の置換（完全一致のみ）: 旧 → 新
TERM_RENAME = {
    "Vertex AI": "Gemini Enterprise Agent Platform",
    "Dataproc": "Managed Service for Apache Spark",
    "NotebookLM": "Gemini Notebook",
}

ALL_OLD = sorted({p[0] for p in PAIRS}, key=len, reverse=True)
ALL_NEW = sorted({p[1] for p in PAIRS} | {"Agent Platform"}, key=len, reverse=True)
NEW_LABEL = {p[1]: p[2] for p in PAIRS}
NEW_LABEL["Agent Platform"] = "Vertex AI"
OLD_TO_NEW = {p[0]: p[1] for p in PAIRS}

PH = "\uE000{}\uE001"


def dual(text):
    store = []

    def mask(s):
        store.append(s)
        return PH.format(len(store) - 1)

    # 1) 保護: 既存の併記・（旧…）・「旧○○」言及
    dual_forms = [f"{n}（{NEW_LABEL[n]}）" for n in NEW_LABEL]
    for df in sorted(dual_forms, key=len, reverse=True):
        text = text.replace(df, mask(df))
    text = re.sub(r"（旧[^）]*）", lambda m: mask(m.group(0)), text)
    name_alt = "|".join(re.escape(n) for n in sorted(set(ALL_OLD + ALL_NEW), key=len, reverse=True))
    text = re.sub(r"旧(?:" + name_alt + r")", lambda m: mask(m.group(0)), text)
    # 新名称＋（旧…）の組み合わせ（括弧だけ保護済みのケース）
    for n in ALL_NEW:
        text = text.replace(n + "（旧", n + "\uE002（旧")  # 直後の二重付与を防ぐ目印
    # 2) 旧名称 → 併記形（長い順）
    for old in ALL_OLD:
        new = OLD_TO_NEW[old]
        text = text.replace(old, mask(f"{new}（{NEW_LABEL[new] if new in NEW_LABEL else old}）".replace(
            f"（{old}）", f"（{old}）")))
    # 3) 新名称（単独）→ 併記形（長い順）。直後が（ または目印の場合は付けない
    for new in ALL_NEW:
        label = NEW_LABEL[new]
        out, i = [], 0
        while True:
            j = text.find(new, i)
            if j < 0:
                out.append(text[i:])
                break
            after = text[j + len(new): j + len(new) + 1]
            out.append(text[i:j])
            if after in ("（", "\uE002"):
                out.append(new)
            else:
                out.append(mask(f"{new}（{label}）"))
            i = j + len(new)
        text = "".join(out)
    text = text.replace("\uE002", "")
    # 4) 保護を戻す
    for idx in range(len(store) - 1, -1, -1):
        text = text.replace(PH.format(idx), store[idx])
    return text


def walk(obj, is_term_head=False):
    """文字列を再帰的に変換。(new_obj, changed_count)"""
    if isinstance(obj, str):
        n = dual(obj)
        return n, (1 if n != obj else 0)
    if isinstance(obj, list):
        c, out = 0, []
        for v in obj:
            nv, nc = walk(v)
            out.append(nv)
            c += nc
        return out, c
    if isinstance(obj, dict):
        c, out = 0, {}
        for k, v in obj.items():
            if k == "term" and isinstance(v, str) and v in TERM_RENAME:
                out[k] = TERM_RENAME[v]
                c += 1
            else:
                nv, nc = walk(v)
                out[k] = nv
                c += nc
        return out, c
    return obj, 0


def invariants(data):
    """質問の不変条件スナップショット"""
    snap = {}
    items = data if isinstance(data, list) else []
    for it in items:
        if isinstance(it, dict) and "answer" in it:
            snap[it.get("id")] = (json.dumps(it.get("answer"), ensure_ascii=False, sort_keys=True),
                                  it.get("multi"), it.get("level"), it.get("section"),
                                  len(it.get("choices", [])))
    return snap


def main():
    files = sorted(glob.glob(str(ROOT / "data" / "*.json")))
    total = 0
    samples = []
    for f in files:
        data = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
        before = invariants(data)
        new_data, changed = walk(data)
        after = invariants(new_data)
        assert before == after, f"不変条件違反: {f}"
        if changed:
            total += changed
            print(f"{pathlib.Path(f).name}: {changed} 件")
            if len(samples) < 400:
                # サンプル収集（浅い走査）
                def collect(a, b, path=""):
                    if isinstance(a, str) and isinstance(b, str) and a != b and len(samples) < 400:
                        samples.append((pathlib.Path(f).name, path, a, b))
                    elif isinstance(a, list) and isinstance(b, list):
                        for x, y in zip(a, b):
                            collect(x, y, path)
                    elif isinstance(a, dict) and isinstance(b, dict):
                        for k in a:
                            collect(a[k], b.get(k), path + "/" + str(k))
                collect(data, new_data)
            if not DRY:
                pathlib.Path(f).write_text(json.dumps(new_data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"合計 {total} 件 (dry-run={DRY})")
    sp = ROOT / "data" / "audit" / "dual-name-samples.txt"
    sp.parent.mkdir(exist_ok=True)
    with open(sp, "w", encoding="utf-8") as fh:
        for fn, path, a, b in samples:
            fh.write(f"--- {fn} {path}\nBEFORE: {a[:300]}\nAFTER:  {b[:300]}\n")
    print(f"サンプル {len(samples)} 件 -> {sp}")


if __name__ == "__main__":
    main()
