#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""要点まとめPDF生成スクリプト。

学習アプリ「Google Cloud資格学習」の教材データ（data/*.json と app/data.js の
メタ情報）から要点を機械的に抽出し、ReportLab で A4 の要点まとめPDFを組む。
旧版（2026-11-26版）と同じ体裁を踏襲する：表紙＋構成表、モード別章立て、
セクション別問題数の棒グラフ、レッスン要点と誤解チェック、重要用語表、付録。

使い方:
    python3 tools/build_summary_pdf.py [出力先PDFパス]
出力先の既定値は app/summary.pdf。
"""
import json
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle,
                                KeepTogether)
from reportlab.graphics.shapes import Drawing, Line, Rect, String

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
DATE_LABEL = "2026-12-05"
DATE_LABEL_JP = "2026年12月5日版"
DOC_TITLE = f"Google Cloud資格学習 要点まとめ（{DATE_LABEL}）"

FONT_DIR = os.path.join(ROOT, "tools", "fonts")
pdfmetrics.registerFont(TTFont("MPLUS1p", os.path.join(FONT_DIR, "MPLUS1p-Regular.ttf")))
pdfmetrics.registerFont(TTFont("MPLUS1p-Bold", os.path.join(FONT_DIR, "MPLUS1p-Bold.ttf")))
pdfmetrics.registerFontFamily("MPLUS1p", normal="MPLUS1p", bold="MPLUS1p-Bold")

BLUE = colors.HexColor("#4472C4")
DARK_BLUE = colors.HexColor("#1F4E9C")
GRID = colors.HexColor("#B4C6E7")
MISCON = colors.HexColor("#A03D2D")
GRAY = colors.HexColor("#595959")

PAGE_W, PAGE_H = A4
MARGIN = 46
TEXT_W = PAGE_W - MARGIN * 2


def load_json(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def load_meta():
    with open(os.path.join(ROOT, "app", "data.js"), encoding="utf-8") as f:
        s = f.read()
    d = json.loads(s[len("window.APP_DATA="):].rstrip().rstrip(";"))
    return d["meta"]


def esc(t):
    # M PLUS 1p の収録外グリフ（→・―）を収録内の字形へ置換する
    t = str(t).replace("→", " › ").replace("―", "—")
    return escape(t).replace("\n", "<br/>")


# ---------- スタイル ----------
def st(name, **kw):
    base = dict(fontName="MPLUS1p", fontSize=9.5, leading=14.5, textColor=colors.black)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "title": st("title", fontName="MPLUS1p-Bold", fontSize=25, leading=34, alignment=TA_CENTER, textColor=DARK_BLUE),
    "subtitle": st("subtitle", fontSize=11.5, leading=17, alignment=TA_CENTER),
    "date": st("date", fontSize=11, leading=16, alignment=TA_CENTER, spaceBefore=10),
    "h1": st("h1", fontName="MPLUS1p-Bold", fontSize=16.5, leading=22, textColor=DARK_BLUE, spaceBefore=4, spaceAfter=8),
    "h2": st("h2", fontName="MPLUS1p-Bold", fontSize=12.5, leading=18, textColor=colors.HexColor("#203864"), spaceBefore=12, spaceAfter=5),
    "h3": st("h3", fontName="MPLUS1p-Bold", fontSize=10.5, leading=15, textColor=GRAY, spaceBefore=8, spaceAfter=3),
    "lesson": st("lesson", fontName="MPLUS1p-Bold", fontSize=10.5, leading=15, spaceBefore=7, spaceAfter=2),
    "body": st("body", spaceAfter=4),
    "bullet": st("bullet", leftIndent=12, spaceAfter=1),
    "miscon": st("miscon", fontSize=9, leading=13.5, leftIndent=12, textColor=MISCON, spaceAfter=1),
    "caption": st("caption", fontSize=8.5, leading=12, alignment=TA_CENTER, textColor=GRAY, spaceBefore=3, spaceAfter=10),
    "toc": st("toc", fontSize=11, leading=19),
    "th": st("th", fontName="MPLUS1p-Bold", fontSize=9, leading=12.5, textColor=colors.white),
    "td": st("td", fontSize=9, leading=12.5),
    "tdc": st("tdc", fontSize=9, leading=12.5, alignment=TA_CENTER),
    "tdterm": st("tdterm", fontSize=8.8, leading=12),
    "tddef": st("tddef", fontSize=8.8, leading=12),
}


def P(text, style="body"):
    return Paragraph(text, S[style])


def make_table(header, rows, widths, caption, align_center_cols=()):
    data = [[P(h, "th") for h in header]]
    for row in rows:
        line = []
        for i, cell in enumerate(row):
            style = "tdc" if i in align_center_cols else "td"
            line.append(P(esc(cell), style))
        data.append(line)
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
        ("GRID", (0, 0), (-1, -1), 0.5, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
    ]))
    return [t, P(caption, "caption")]


def terms_table(terms):
    data = [[P("用語", "th"), P("定義", "th")]]
    for t in terms:
        label = t["term"] + (f"（{t['reading']}）" if t.get("reading") else "")
        data.append([P(esc(label), "tdterm"), P(esc(t["definition"]), "tddef")])
    t = Table(data, colWidths=[150, TEXT_W - 150], repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), BLUE),
        ("GRID", (0, 0), (-1, -1), 0.5, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def bar_chart(items, caption):
    """items: [(ラベル, 数値)] の横棒グラフ。"""
    label_w = 215
    bar_max = TEXT_W - label_w - 34
    vmax = max(v for _, v in items) or 1
    row_h = 15.5
    d = Drawing(TEXT_W, row_h * len(items) + 4)
    for i, (label, v) in enumerate(items):
        y = row_h * (len(items) - i - 1) + 3
        d.add(String(label_w - 5, y + 2.5, label, fontName="MPLUS1p", fontSize=8.6, textAnchor="end"))
        w = bar_max * v / vmax
        d.add(Rect(label_w, y, w, 9.5, fillColor=BLUE, strokeColor=None))
        d.add(String(label_w + w + 5, y + 2.5, str(v), fontName="MPLUS1p", fontSize=8.6))
    return [d, P(caption, "caption")]


def lesson_blocks(lesson):
    out = [P(esc(lesson["title"]), "lesson")]
    for kp in lesson.get("keyPoints", []):
        out.append(P("・" + esc(kp), "bullet"))
    for mc in lesson.get("meta", {}).get("misconceptions", []) or []:
        out.append(P("誤解チェック：" + esc(mc), "miscon"))
    return out


# ---------- 章の構築 ----------
def cert_chapter(num, mode, label, meta):
    lessons = load_json(f"{mode}-lessons.json")
    terms = load_json(f"{mode}-terms.json")
    questions = load_json(f"{mode}-questions.json")
    quizzes = load_json(f"{mode}-quizzes.json")
    sections = meta["sections"]  # S1.. -> 試験セクション名
    story = []
    story.append(P(f"第{num}章 {label}", "h1"))
    courses = sorted({l["section"] for l in lessons})
    n_quiz_only = sum(1 for q in questions if q["section"] == "SK")
    n_bank = len(questions) - n_quiz_only
    story.append(P(
        f"この章の教材は、学習パスの{len(courses)}コース（レッスン{len(lessons)}本、"
        f"コースクイズ{len(quizzes)}回分）、問題バンク{n_bank}問とコースクイズ専用{n_quiz_only}問、"
        f"用語{len(terms)}語で構成されます。レッスンはGoogle Skillsの学習パスのコース順に並び、"
        f"問題と用語は公式試験ガイドのセクションで分類します。", "body"))

    # 表X-1 コース構成
    quiz_by_course = {}
    for z in quizzes:
        quiz_by_course[z["course"]] = quiz_by_course.get(z["course"], 0) + 1
    rows = []
    for c in courses:
        ls = [l for l in lessons if l["section"] == c]
        cid = ls[0]["course"]
        rows.append([c, ls[0]["courseTitle"], str(len(ls)), str(quiz_by_course.get(cid, 0))])
    story += make_table(["コース", "コース名（Google Skills）", "レッスン", "クイズ"],
                        rows, [52, TEXT_W - 52 - 110, 55, 55],
                        f"表{num}-1 {label}のコース構成", align_center_cols=(0, 2, 3))

    # 表X-2 試験セクション構成
    rows = []
    for s, title in sections.items():
        nq = sum(1 for q in questions if q["section"] == s)
        nt = sum(1 for t in terms if t["section"] == s)
        rows.append([s, title, str(nq), str(nt)])
    if n_quiz_only:
        rows.append(["—", "コースクイズ専用（試験セクション外）", str(n_quiz_only), "―"])
    story += make_table(["セクション", "試験ガイドの分野", "問題", "用語"],
                        rows, [58, TEXT_W - 58 - 110, 55, 55],
                        f"表{num}-2 {label}の試験セクション構成", align_center_cols=(0, 2, 3))

    # 図X-1 セクション別問題数
    items = [(f"{s} {title}", sum(1 for q in questions if q["section"] == s))
             for s, title in sections.items()]
    story += bar_chart(items, f"図{num}-1 セクション別問題数")

    # レッスン（コース順）
    for c in courses:
        ls = sorted([l for l in lessons if l["section"] == c], key=lambda l: l.get("order", 0))
        story.append(P(f"{c} {ls[0]['courseTitle']}", "h2"))
        prev_module = None
        for l in ls:
            mt = l.get("moduleTitle")
            if mt and mt != prev_module:
                story.append(P(esc(mt), "h3"))
                prev_module = mt
            story += lesson_blocks(l)

    # 用語（試験セクション別）
    for s, title in sections.items():
        ts = [t for t in terms if t["section"] == s]
        if not ts:
            continue
        story.append(P(f"{s} {title}の重要用語（{len(ts)}語）", "h2"))
        story.append(terms_table(ts))
        story.append(Spacer(1, 6))
    return story


def plain_chapter(num, mode, label, meta):
    lessons = load_json(f"{mode}-lessons.json")
    terms = load_json(f"{mode}-terms.json")
    questions = load_json(f"{mode}-questions.json")
    sections = meta["sections"]
    story = []
    story.append(P(f"第{num}章 {label}", "h1"))
    story.append(P(
        f"この章の教材は、レッスン{len(lessons)}本、問題{len(questions)}問、"
        f"用語{len(terms)}語で構成されます。{len(sections)}つのセクションに分け、"
        f"各セクションにレッスン2本を置く構成です。", "body"))
    rows = []
    for s, title in sections.items():
        rows.append([s, title,
                     str(sum(1 for l in lessons if l["section"] == s)),
                     str(sum(1 for q in questions if q["section"] == s)),
                     str(sum(1 for t in terms if t["section"] == s))])
    story += make_table(["セクション", "テーマ", "レッスン", "問題", "用語"],
                        rows, [58, TEXT_W - 58 - 165, 55, 55, 55],
                        f"表{num}-1 {label}のセクション構成", align_center_cols=(0, 2, 3, 4))
    items = [(f"{s} {title}", sum(1 for q in questions if q["section"] == s))
             for s, title in sections.items()]
    story += bar_chart(items, f"図{num}-1 セクション別問題数")
    for s, title in sections.items():
        story.append(P(f"{s} {title}", "h2"))
        for l in [l for l in lessons if l["section"] == s]:
            story += lesson_blocks(l)
        ts = [t for t in terms if t["section"] == s]
        if ts:
            story.append(P(f"{s}の重要用語（{len(ts)}語）", "h2"))
            story.append(terms_table(ts))
            story.append(Spacer(1, 6))
    return story


def build(out_path):
    meta = load_meta()
    counts = {}
    for mode in ["cdl", "genai", "nlm", "gcloud"]:
        counts[mode] = (
            len(load_json(f"{mode}-lessons.json")),
            len(load_json(f"{mode}-questions.json")),
            len(load_json(f"{mode}-terms.json")),
        )
    total_lessons = sum(v[0] for v in counts.values())
    total_terms = sum(v[2] for v in counts.values())
    # 全部統合モードの問題数はクイズ専用問題を除いた収録数（data.js の all と一致）
    total_questions_all = 1039

    story = []
    # ---- 表紙 ----
    story.append(Spacer(1, 52))
    story.append(P("Google Cloud資格学習", "title"))
    story.append(P("要点まとめ", "title"))
    story.append(Spacer(1, 8))
    story.append(P("Cloud Digital Leader／Generative AI Leader／Gemini Notebook（NotebookLM）・Studio／Google Cloud", "subtitle"))
    story.append(P(DATE_LABEL_JP, "date"))
    story.append(Spacer(1, 26))
    rows = [
        ["Cloud Digital Leader（CDL）", "コース6・試験6分野", str(counts["cdl"][0]), str(counts["cdl"][1]), str(counts["cdl"][2])],
        ["Generative AI Leader", "コース5・試験4分野", str(counts["genai"][0]), str(counts["genai"][1]), str(counts["genai"][2])],
        ["Gemini Notebook（NotebookLM）・Studio", "8セクション", str(counts["nlm"][0]), str(counts["nlm"][1]), str(counts["nlm"][2])],
        ["Google Cloud（教養）", "8セクション", str(counts["gcloud"][0]), str(counts["gcloud"][1]), str(counts["gcloud"][2])],
        ["合計（全部統合モードの収録数）", "—", str(total_lessons), str(total_questions_all), str(total_terms)],
    ]
    story += make_table(["モード", "構成", "レッスン", "問題", "用語"], rows,
                        [168, 118, 72, 72, TEXT_W - 168 - 118 - 72 - 72],
                        "表1 全モードの教材構成（アプリの教材データから集計）", align_center_cols=(1, 2, 3, 4))
    story.append(P(
        "問題数の内訳として、CDLの308問にはコースクイズ専用4問、Generative AI Leaderの281問には"
        "コースクイズ専用46問を含みます。全部統合モードはコースクイズ専用問題を除いて収録するため、"
        "合計は1,039問となります。", "body"))
    story.append(P("本資料について", "h2"))
    story.append(P(
        "本資料は、学習アプリ「Google Cloud資格学習」の教材データ（レッスンの要点、用語集、問題バンク）から"
        "要点を機械的に抽出・整形したものです。各レッスンの要点と「よくある誤解」、セクション別の重要用語を"
        "モード別に収録します。資格2モードのレッスンは、Google Skillsの学習パス（CDLは6コース、Generative AI "
        "Leaderは5コース）の構成と順序に沿って再構成した内容で、問題と用語の分類は公式試験ガイド"
        "（CDLは2026年8月12日改定の6セクション版、Generative AI Leaderは4分野版）に準拠します。"
        "Gemini Notebook（NotebookLM）・StudioとGoogle Cloud（教養）の2モードは、Skillsと上位のGoogle認定資格の範囲も含めて"
        "拡充した教養モードで、各8セクション構成です。", "body"))
    story.append(P("目次", "h2"))
    for line in ["第1章 Cloud Digital Leader（CDL）",
                 "第2章 Generative AI Leader",
                 "第3章 Gemini Notebook（NotebookLM）・Studio",
                 "第4章 Google Cloud（教養）",
                 "付録 全モード比較と試験形式"]:
        story.append(P(line, "toc"))
    story.append(PageBreak())

    # ---- 本編 ----
    story += cert_chapter(1, "cdl", "Cloud Digital Leader（CDL）", meta["cdl"])
    story.append(PageBreak())
    story += cert_chapter(2, "genai", "Generative AI Leader", meta["genai"])
    story.append(PageBreak())
    story += plain_chapter(3, "nlm", "Gemini Notebook（NotebookLM）・Studio", meta["nlm"])
    story.append(PageBreak())
    story += plain_chapter(4, "gcloud", "Google Cloud（教養）", meta["gcloud"])
    story.append(PageBreak())

    # ---- 付録 ----
    story.append(P("付録 全モード比較と試験形式", "h1"))
    n_quiz_cdl = len(load_json("cdl-quizzes.json"))
    n_quiz_genai = len(load_json("genai-quizzes.json"))
    rows = [
        ["レッスン数", str(counts["cdl"][0]), str(counts["genai"][0]), str(counts["nlm"][0]), str(counts["gcloud"][0])],
        ["問題数", str(counts["cdl"][1]), str(counts["genai"][1]), str(counts["nlm"][1]), str(counts["gcloud"][1])],
        ["用語数", str(counts["cdl"][2]), str(counts["genai"][2]), str(counts["nlm"][2]), str(counts["gcloud"][2])],
        ["コース数／セクション数", "コース6・試験6分野", "コース5・試験4分野", "8セクション", "8セクション"],
        ["コースクイズ数", str(n_quiz_cdl), str(n_quiz_genai), "―", "―"],
    ]
    w0 = 118
    w_rest = (TEXT_W - w0) / 4
    story += make_table(["項目", "Cloud Digital Leader（CDL）", "Generative AI Leader", "Gemini Notebook（NotebookLM）・Studio", "Google Cloud（教養）"],
                        rows, [w0, w_rest, w_rest, w_rest, w_rest],
                        "表A-1 全モード比較", align_center_cols=(1, 2, 3, 4))
    story += bar_chart([("Cloud Digital Leader（CDL）", counts["cdl"][1]),
                        ("Generative AI Leader", counts["genai"][1]),
                        ("Gemini Notebook（NotebookLM）・Studio", counts["nlm"][1]),
                        ("Google Cloud（教養）", counts["gcloud"][1])],
                       "図A-1 モード別問題数")
    story.append(P("資格試験の形式（公式試験ガイドより）", "h2"))
    rows = [
        ["位置づけ", "Foundational（基礎）", "Foundational（基礎）"],
        ["前提条件", "なし", "なし"],
        ["試験時間", "90分", "90分"],
        ["問題数", "50〜60問（多肢選択・複数選択）", "50〜60問（多肢選択・複数選択）"],
        ["受験料", "99米ドル（税別）", "99米ドル（税別）"],
        ["日本語対応", "あり", "あり"],
        ["有効期間", "3年", "3年"],
        ["合格点", "非公開", "非公開"],
    ]
    story += make_table(["項目", "Cloud Digital Leader", "Generative AI Leader"], rows,
                        [76, (TEXT_W - 76) / 2, (TEXT_W - 76) / 2],
                        "表A-2 資格試験の形式")
    story.append(P(
        "アプリの模試は、資格2モードでは本番形式に合わせた90分・55問で実施し、分野別の配分抽選、"
        "見直しフラグ、中断と再開に対応しています。合格点は公式に公開されていないため、アプリの90%は"
        "学習上の目安として示す値です。Gemini Notebook（NotebookLM）・StudioとGoogle Cloud（教養）の2モードは"
        "資格試験対策ではなく、アプリ内の総合テスト（30問、全部統合モードは55問）で正答率のみを"
        "確認する学習用モードです。", "body"))

    def on_page(canvas, doc):
        canvas.saveState()
        canvas.setFont("MPLUS1p", 7.5)
        canvas.setFillColor(GRAY)
        canvas.drawString(MARGIN, PAGE_H - 30, DOC_TITLE)
        canvas.setFont("MPLUS1p", 9)
        canvas.drawCentredString(PAGE_W / 2, 26, f"- {doc.page} -")
        canvas.restoreState()

    doc = BaseDocTemplate(out_path, pagesize=A4,
                          leftMargin=MARGIN, rightMargin=MARGIN,
                          topMargin=44, bottomMargin=40,
                          title=DOC_TITLE, author="Google Cloud資格学習")
    frame = Frame(MARGIN, 40, TEXT_W, PAGE_H - 84, id="main")
    doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=on_page)])
    doc.build(story)
    print(f"built: {out_path}")


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "app", "summary.pdf")
    build(out)
