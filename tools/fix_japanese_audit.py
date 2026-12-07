#!/usr/bin/env python3
"""Japanese audit fixes 2026-12-07. Wording only: answers/multi/level never change."""
import json, re, sys, copy

BASE = '/home/hatch/workspace/google-cloud-master/data/'
QFILES = ['cdl-questions.json', 'genai-questions.json', 'nlm-questions.json', 'gcloud-questions.json']
log = []

def load(name):
    d = json.load(open(BASE + name))
    return d

def save(name, d):
    json.dump(d, open(BASE + name, 'w'), ensure_ascii=False, indent=1)

def qlist(d):
    return d if isinstance(d, list) else d['questions']

def llist(d):
    return d if isinstance(d, list) else d['lessons']

def tlist(d):
    return d if isinstance(d, list) else d['terms']

def deep_replace(obj, old, new):
    n = 0
    if isinstance(obj, str):
        return obj.replace(old, new), obj.count(old)
    if isinstance(obj, list):
        out = []
        for v in obj:
            nv, c = deep_replace(v, old, new); out.append(nv); n += c
        return out, n
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            nv, c = deep_replace(v, old, new); out[k] = nv; n += c
        return out, n
    return obj, 0

banks = {}
inv_before = {}
for f in QFILES:
    d = load(f); banks[f] = d
    for q in qlist(d):
        inv_before[q['id']] = (json.dumps(q.get('answer'), ensure_ascii=False), q.get('multi'), q.get('level'), len(q['choices']))

def getq(f, qid):
    for q in qlist(banks[f]):
        if q['id'] == qid: return q
    raise KeyError(qid)

def set_choice(f, qid, idx, new, why):
    q = getq(f, qid); old = q['choices'][idx]
    q['choices'][idx] = new
    log.append({'file': f, 'id': qid, 'field': f'choices[{idx}]', 'old': old, 'new': new, 'why': why})

def set_field(f, qid, field, new, why):
    q = getq(f, qid); old = q[field]
    q[field] = new
    log.append({'file': f, 'id': qid, 'field': field, 'old': old, 'new': new, 'why': why})

def sub_in_choice(f, qid, idx, old_part, new_part, why):
    q = getq(f, qid); old = q['choices'][idx]
    assert old_part in old, (f, qid, idx, old)
    set_choice(f, qid, idx, old.replace(old_part, new_part), why)

def sub_in_field(f, qid, field, old_part, new_part, why):
    q = getq(f, qid); old = q[field]
    assert old_part in old, (f, qid, field)
    set_field(f, qid, field, old.replace(old_part, new_part), why)

# ---------- P1: multi/single question-ending normalization ----------
for f in QFILES:
    for q in qlist(banks[f]):
        t = q['question']
        new = None
        if t.endswith('を2つ選ぶ問題である。'):
            assert q.get('multi'), q['id']
            new = t[:-len('を2つ選ぶ問題である。')] + 'はどれか。（2つ選択）'
        elif t.endswith('を選ぶ問題である。'):
            assert not q.get('multi'), q['id']
            new = t[:-len('を選ぶ問題である。')] + 'はどれか。'
        elif t.endswith('を2つ選べ。（2つ選択）'):
            new = t[:-len('を2つ選べ。（2つ選択）')] + 'はどれか。（2つ選択）'
        elif t.endswith('を選べ。（2つ選択）'):
            new = t[:-len('を選べ。（2つ選択）')] + 'はどれか。（2つ選択）'
        elif t.endswith('を2つ選べ。'):
            assert q.get('multi'), q['id']
            new = t[:-len('を2つ選べ。')] + 'はどれか。（2つ選択）'
        if new and new != t:
            log.append({'file': f, 'id': q['id'], 'field': 'question', 'old': t, 'new': new, 'why': '設問末尾の形式統一'})
            q['question'] = new

# ---------- P2: NLM meta tag strip ----------
pat_tag = re.compile(r'（[^）]*標準的な使い方に含まれる）')
for q in qlist(banks['nlm-questions.json']):
    for i, c in enumerate(q['choices']):
        if pat_tag.search(c):
            set_choice('nlm-questions.json', q['id'], i, pat_tag.sub('', c), 'NLMメタタグ除去')

# ---------- P3: NLM explanation missing period before 他の選択肢は ----------
pat_period = re.compile(r'([^。]) 他の選択肢は、')
for q in qlist(banks['nlm-questions.json']):
    e = q['explanation']
    if pat_period.search(e):
        set_field('nlm-questions.json', q['id'], 'explanation', pat_period.sub(r'\1。他の選択肢は、', e), '句点欠落の補完')

# ---------- P4: GenAI s3 broken tails (explicit) ----------
GEN_S3 = {
 ('gen-s3-001',1): 'モデルが一度に処理できるトークン数の上限のこと',
 ('gen-s3-001',2): 'モデルが生成を途中で停止する安全機能のこと',
 ('gen-s3-001',3): '学習時に使えたGPUメモリの上限のこと',
 ('gen-s3-003',0): 'モデルの推論速度が向上すること',
 ('gen-s3-003',1): '出力トークン数が自動的に増えること',
 ('gen-s3-003',3): 'APIの料金体系が変更されること',
 ('gen-s3-013',2): 'プロンプトが不要になること',
 ('gen-s3-019',1): '1つのプロンプトに情報を詰め込む手法',
 ('gen-s3-019',2): '同じ質問を無限に繰り返す手法',
 ('gen-s3-019',3): 'パラメータをランダムに変える手法',
 ('gen-s3-027',0): 'プロンプトを書く必要が完全になくなること',
 ('gen-s3-027',1): 'オフライン専用の仕組みであること',
 ('gen-s3-040',0): '温度は出力の最大長を直接決めること',
 ('gen-s3-040',3): 'top-pはモデルの学習率を決めること',
}
for (qid, idx), new in GEN_S3.items():
    set_choice('genai-questions.json', qid, idx, new, '文末崩壊の除去')

# ---------- P5: GC s3 broken/dangling tails (explicit) ----------
GC_S3 = {
 ('gcl-s3-005',1): '列指向ストレージでペタバイト級の分析クエリを実行するためのデータウェアハウスに分類されるもの',
 ('gcl-s3-010',1): '蓄積されたデータに対してSQLを実行し、集計結果を返すウェアハウスである',
 ('gcl-s3-016',2): 'データウェアハウスの中でSQL集計を高速化するための拡張機能に分類されるもの',
 ('gcl-s3-022',2): '利用にあたってはGPUクラスタを自前で運用しなければならない',
 ('gcl-s3-029',2): 'Looker のダッシュボード上で、グラフの色を変更して予測を表現するもの',
 ('gcl-s3-032',0): '分析の重い集計は、業務用データベースへ直接かけ続けるのが原則である',
 ('gcl-s3-004',2): 'ドキュメント単位で柔軟にデータを保持する Firestore のコレクション',
 ('gcl-s3-007',0): 'メッセージ配信を担い、データの永続的な関係管理は行わない Pub/Sub',
 ('gcl-s3-008',1): 'メッセージの中継専用で、データの保存先にはならない Pub/Sub',
 ('gcl-s3-009',1): '蓄積した大量データのSQL分析には Firestore を使う',
 ('gcl-s3-012',1): 'Translation API で受け取り、Cloud SQL でストリーム変換する',
 ('gcl-s3-015',0): '定義を変えると、過去に保存した元データそのものが自動で書き換わる',
 ('gcl-s3-018',3): 'Google Workspace のメール機能を置き換える新しいメッセージ基盤である',
 ('gcl-s3-019',0): 'プロトタイプ検証を素早く行うための AI Studio',
 ('gcl-s3-026',0): 'ストリーム処理を行う Dataflow のパイプライン',
 ('gcl-s3-028',1): 'SQL を使わず、画像データだけを対象に学習する専用ツールである',
 ('gcl-s3-030',1): '画像認識モデルを大量の画像で一から設計し、細部まで調整したい場面',
 ('gcl-s3-033',3): '事前学習済みAPIと基盤モデルの違いを検討せず、名前の新しさだけで決める',
}
for (qid, idx), new in GC_S3.items():
    set_choice('gcloud-questions.json', qid, idx, new, '文法破綻・継ぎ足し文末の除去')

# ---------- P6: GenAI filler prefixes ----------
PREFIXES = ['本番環境への正式な導入を想定した場合には、', 'エンタープライズ向けの公式な位置づけとしては、',
            '業務システムとの連携を重視する構成においては、', '業務システムとの連携と大規模運用を同時に重視する構成においては、',
            '複数部門への展開と統制の両立を前提とした導入ケースにおいては、']
for q in qlist(banks['genai-questions.json']):
    for i, c in enumerate(q['choices']):
        for p in PREFIXES:
            if c.startswith(p):
                set_choice('genai-questions.json', q['id'], i, c[len(p):], '無関係な前置きの除去')

# ---------- P7: 指す、概念 ----------
for i in (1, 2, 3):
    sub_in_choice('cdl-questions.json', 'cdl-s5-031', i, 'を指す、概念', 'を指す概念', '読点位置の修正')

# ---------- Explicit question fixes ----------
set_field('cdl-questions.json', 'cdl-s1-003', 'question',
          'アプリケーションを動かす土台全体を指し、計算資源、通信の仕組み、データを置く仕組みを含む範囲を表す用語はどれか。', '冗長な設問の整理')
set_choice('cdl-questions.json', 'cdl-s1-027', 2, 'ワークロードが自動的かつ無料で運用されるようになる利点', '不自然な名詞連結の修正')
sub_in_choice('cdl-questions.json', 'cdl-s1-035', 2, '担い遅延', '担い、遅延', '読点の補完')
set_field('cdl-questions.json', 'cdl-s2-035', 'question',
          getq('cdl-questions.json', 'cdl-s2-035')['question'].replace('状態を目指す取り組みはどれか。', '状態として正しいものはどれか。'), '設問と選択肢の呼応')
set_choice('cdl-questions.json', 'cdl-s4-023', 0, '需要に応じてリソースを拡張・縮小でき、障害時も継続しやすい性質', '助詞のねじれ修正')
sub_in_choice('cdl-questions.json', 'cdl-s4-046', 0, '新しく新設', '新設', '重複表現の除去')
# trailing redundant parentheticals
for f, qid, idx in [('cdl-questions.json','cdl-s2-015',2), ('nlm-questions.json','nlm-002',0), ('nlm-questions.json','nlm-007',1),
                    ('nlm-questions.json','nlm-010',0), ('nlm-questions.json','nlm-014',0), ('nlm-questions.json','nlm-017',1)]:
    q = getq(f, qid); old = q['choices'][idx]
    assert old.endswith('）') and '（' in old, (qid, old)
    set_choice(f, qid, idx, old[:old.rindex('（')], '括弧内の言い換え反復を除去')
sub_in_choice('nlm-questions.json', 'nlm-216', 3, '： ', '：', '書式の統一')
sub_in_choice('gcloud-questions.json', 'gcl-s2-018', 3, ' Kubernetes', 'Kubernetes', '文頭スペース除去')

set_choice('genai-questions.json', 'gen-s1-025', 3, '動画の字幕を自動で翻訳できる点', '文末の統一')
set_choice('genai-questions.json', 'gen-s1-025', 1, 'データを移さずに、その場で学習できる点', '語順・助詞の修正')
sub_in_choice('genai-questions.json', 'gen-s1-036', 1, '種類数の多さ具合', '種類の多さ', '非標準の語形')
sub_in_choice('genai-questions.json', 'gen-s1-036', 3, '経過年数の長さ具合', '経過年数の長さ', '非標準の語形')
sub_in_field('genai-questions.json', 'gen-s2-046', 'question', '回答文の経由で', '回答文経由で', '助詞の誤り')
set_field('genai-questions.json', 'gen-s1-047', 'question', '検索拡張生成（RAG）の仕組みはどれか。', '設問と選択肢の対応（課題→仕組み）')
set_choice('genai-questions.json', 'gen-s1-003', 3, '一度作れば環境が変わっても再学習は不要という点', '文末の統一')
sub_in_field('genai-questions.json', 'gen-s1-055', 'question', 'について、決まったスキーマを持たない自由な形式ではなく、行と列で整理され', 'について、行と列で整理され', '二重構造の簡略化')
set_field('genai-questions.json', 'gen-s2-056', 'question',
          'サードパーティ製の既製の連携パッケージ（plugins）をコードとしてエージェントに追加する形の利点はどれか。', '回りくどい修飾の整理')

# ---------- Explanation fixes ----------
sub_in_field('cdl-questions.json', 'cdl-s4-023', 'explanation', '需要に応じてリソースを拡張と縮小ができ障害時も', '需要に応じてリソースの拡張と縮小ができ、障害時も', '助詞混線の修正')
set_field('cdl-questions.json', 'cdl-s3-035', 'explanation',
          getq('cdl-questions.json', 'cdl-s3-035')['explanation'].replace(
              '正解はVision APIは画像の分析に使う、Speech-to-Text APIは音声の文字起こしに使う、の二つだ。',
              '正解は、Vision APIを画像の分析に使うことと、Speech-to-Text APIを音声の文字起こしに使うことの二つだ。'), '二重の「は」の解消')
for qid in ('cdl-s1-039', 'cdl-s1-047'):
    e = getq('cdl-questions.json', qid)['explanation']
    m = re.match(r'他の選択肢は、(.+)、であり(.+)。$', e)
    if m:
        items = m.group(1).split('、')
        joined = '、'.join(x + 'というもの' for x in items)
        set_field('cdl-questions.json', qid, 'explanation', f'他の選択肢は、{joined}であり、{m.group(2)}。', '列挙文の流れの改善')
    else:
        print('WARN no match', qid, e[:80])
sub_in_field('cdl-questions.json', 'cdl-s6-032', 'explanation',
             'Loggingはログの収集と検索の製品であり、異常の検知の起点にはならない上、Traceはログを確認する製品ではない。',
             'Loggingはログの収集と検索の製品であり、異常の検知の起点にはならない。Traceもログを確認する製品ではない。', '主語のねじれ修正')
sub_in_field('genai-questions.json', 'sk-c1-q3-5', 'explanation', '視聴者の情報へのアクセスは字幕の価値の一面であり、無関係ではない。',
             '視聴者が情報へアクセスしやすくなる点も字幕の価値の一面であり、無関係ではない。', '意味の取り違え防止')
sub_in_field('nlm-questions.json', 'nlm-021', 'explanation', 'ぼかする', 'ぼかす', '非標準の語形')
sub_in_field('nlm-questions.json', 'nlm-105', 'explanation', '高すぐ', '高すぎる', '語形の破綻')
sub_in_field('nlm-questions.json', 'nlm-205', 'explanation', '形式だった往復', '形式ばった往復', '誤記の修正')
# NLM multi-answer quote split
for q in qlist(banks['nlm-questions.json']):
    ans = q.get('answer')
    if isinstance(ans, list) and len(ans) == 2:
        e = q['explanation']
        joined = '「' + q['choices'][ans[0]] + 'と' + q['choices'][ans[1]] + '」'
        if joined in e:
            split = '「' + q['choices'][ans[0]] + '」と「' + q['choices'][ans[1]] + '」'
            set_field('nlm-questions.json', q['id'], 'explanation', e.replace(joined, split), '正解引用の分割')

for f in QFILES:
    save(f, banks[f])

# ---------- Lessons ----------
cdlL = load('cdl-lessons.json'); genL = load('genai-lessons.json'); gcL = load('gcloud-lessons.json')
BOILER = 'さらに、模擬試験や演習問題で誤った選択肢がなぜ誤りなのかを言語化する練習を取り入れると、知識が定着しやすくなる。本レッスンの要点を、自分の業務や身近なサービスに置き換えて説明できる状態を目指すこと。置き換えの過程で曖昧な部分が見つかれば、それが次の復習で優先すべき論点になる。'
n_boiler = 0
for l in llist(cdlL):
    if BOILER in l.get('body', ''):
        l['body'] = l['body'].replace('\n\n' + BOILER, '').replace(BOILER, '')
        n_boiler += 1
        log.append({'file': 'cdl-lessons.json', 'id': l['id'], 'field': 'body', 'why': '定型段落の重複を削除', 'count': 1})
print('boilerplate removed:', n_boiler)

PREREQ = {
 'skd-c1-l10': ('cdl-lesson-s1-1の内容（クラウド活用の利点）', 'skd-c1-l06の内容（クラウド活用の利点）'),
 'skd-c2-l05': ('cdl-lesson-s2-1の内容（データの種別と蓄える仕組みの違い）', 'skd-c2-l03の内容（データの種別と蓄える仕組みの違い）'),
 'skd-c3-l09': ('cdl-lesson-s3-1の内容（AI/MLの基礎とデータ品質）', 'skd-c3-l02の内容（AI/MLの基礎とデータ品質）'),
 'skd-c4-l02': ('cdl-lesson-s1-2の内容（サービスモデルと責任分界）', 'skd-c1-l10の内容（サービスモデルと責任分界）'),
 'skd-c4-l03': ('cdl-lesson-s4-1の内容（移行戦略とコンピュートの基本用語）', 'skd-c4-l02の内容（移行戦略とコンピュートの基本用語）'),
 'skd-c5-l06': ('cdl-lesson-s5-1の内容（責任共有モデル、CIA、最小権限）', 'skd-c5-l02の内容（責任共有モデル、CIA、最小権限）'),
 'skd-c6-l03': ('cdl-lesson-s1-1の内容（従量課金の考え方）', 'skd-c1-l04の内容（従量課金の考え方）'),
 'skd-c6-l07': ('cdl-lesson-s6-1の内容（コスト管理とリソース階層）', 'skd-c6-l03の内容（コスト管理とリソース階層）'),
}
for l in llist(cdlL):
    if l['id'] in PREREQ:
        old, new = PREREQ[l['id']]
        pre = (l.get('meta') or {}).get('prerequisites') or []
        done = False
        for i, p in enumerate(pre):
            if old in str(p):
                pre[i] = str(p).replace(old, new); done = True
        assert done, l['id']
        log.append({'file': 'cdl-lessons.json', 'id': l['id'], 'field': 'meta.prerequisites', 'old': old, 'new': new, 'why': '前提レッスン参照の実在ID化'})

for l in llist(cdlL):
    if l['id'] in ('skd-c3-l07', 'skd-c3-l09'):
        nl, c1 = deep_replace(l, '事前学習済みAPI', '事前構築済みAPI')
        nl, c2 = deep_replace(nl, '事前学習API', '事前構築済みAPI')
        if c1 or c2:
            l.clear(); l.update(nl)
            log.append({'file': 'cdl-lessons.json', 'id': l['id'], 'field': '*', 'why': 'API表記の統一（事前構築済みAPI）', 'count': c1 + c2})
    if l['id'] == 'skd-c2-l04':
        kt = (l.get('meta') or {}).get('keyTerms') or []
        removed = [t for t in kt if t in ('ジェネシス', 'アクティベーション')]
        assert len(removed) == 2
        l['meta']['keyTerms'] = [t for t in kt if t not in ('ジェネシス', 'アクティベーション')]
        log.append({'file': 'cdl-lessons.json', 'id': l['id'], 'field': 'meta.keyTerms', 'old': str(removed), 'why': '本文に現れない用語を重要用語から除外'})
    if l['id'] == 'skd-c4-l02':
        assert '- Repurchase：既存製品をやめ SaaS 等の別製品へ乗り換える' in l['body']
        l['body'] = l['body'].replace('- Repurchase：既存製品をやめ SaaS 等の別製品へ乗り換える',
                                      '- Reimagine：移行を機に製品やビジネス自体を再構想する')
        log.append({'file': 'cdl-lessons.json', 'id': l['id'], 'field': 'body', 'why': '6R一覧をコース・要約・問題と統一（Repurchase→Reimagine）'})
    if l['id'] == 'skd-c4-l03':
        old = 'Google Cloud では Anthos を中核とする Google Cloud の分散クラウドの仕組みにより'
        assert old in l['body']
        l['body'] = l['body'].replace(old, 'Google Cloud では GKE Enterprise（旧Anthos）を中核とする分散クラウドの仕組みにより')
        log.append({'file': 'cdl-lessons.json', 'id': l['id'], 'field': 'body', 'why': '現行名称への統一と重複の解消'})

for l in llist(genL):
    if l['id'].startswith('sk-c2-') or l['id'].startswith('sk-c3-'):
        nl, c = deep_replace(l, '重要条件は', '重要な条件は')
        if c:
            l.clear(); l.update(nl)
            log.append({'file': 'genai-lessons.json', 'id': l['id'], 'field': '*', 'why': '定型句の統一（重要な条件は）', 'count': c})
    if l['id'] == 'sk-c3-l13':
        nl, c = deep_replace(l, 'といった  リズム を', 'といったリズムを')
        if c:
            l.clear(); l.update(nl)
            log.append({'file': 'genai-lessons.json', 'id': l['id'], 'field': 'body', 'why': '混入スペースの除去', 'count': c})

for l in llist(gcL):
    if l['id'] == 'gcl-lesson-s5-2':
        assert '行き先は大きく5つに分かれる' in l['body']
        l['body'] = l['body'].replace('行き先は大きく5つに分かれる', '行き先は大きく6つに分かれる').replace('対象システムごとに5つの行き先へ', '対象システムごとに6つの行き先へ')
        l['title'] = l['title'].replace('（移す・替える・買う・残す・捨てる）', '（移す・替える・買う・作り替える・残す・捨てる）')
        log.append({'file': 'gcloud-lessons.json', 'id': l['id'], 'field': 'body/title', 'why': '行き先の数を本文の列挙（6つ）に統一'})
    if l['id'] == 'gcl-lesson-s8-2':
        s = 'あわせてFinOpsの文化面では、コストの可視化と共同責任が、使い方の改善を支える土台になる。'
        assert s in l['body']
        l['body'] = l['body'].replace(s, '')
        log.append({'file': 'gcloud-lessons.json', 'id': l['id'], 'field': 'body', 'why': '文脈から浮いた一文を削除'})

save('cdl-lessons.json', cdlL); save('genai-lessons.json', genL); save('gcloud-lessons.json', gcL)

# ---------- Invariants ----------
bad = 0
for f in QFILES:
    d = load(f)
    for q in qlist(d):
        now = (json.dumps(q.get('answer'), ensure_ascii=False), q.get('multi'), q.get('level'), len(q['choices']))
        if inv_before[q['id']] != now:
            print('INVARIANT VIOLATION', q['id'], inv_before[q['id']], now); bad += 1
print('invariant violations:', bad)
print('total changes logged:', len(log))
json.dump(log, open(BASE + 'audit/japanese-audit-fix-20261207.json', 'w'), ensure_ascii=False, indent=1)
