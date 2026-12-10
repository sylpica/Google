// Bias gate: recomputes bias tallies from the real question bank and fails (exit 1)
// when any gated metric exceeds its threshold, per file.
// - Length (N6): correct answer uniquely longest in > 40% of single-answer questions.
// - Assertive / hedge wording (N11): |rate in correct choices - rate in distractor choices| > 5pt.
// Assertive = 必ず/全て/絶対/決して/のみ etc. (cue: "assertive => wrong").
// Hedge = を含む/など/場合がある etc. (cue: "hedged/broad => correct").
// - Keyword overlap (N11): the choice with the uniquely highest character-bigram
// overlap with the question text is the correct answer in > 40% of questions.
// - Numeric median (N11): informational unless >= 10 fully-numeric questions exist;
// then fails if the median-is-correct rate is > 80% or < 20%.
import { readFileSync} from 'fs';
const FILES = ['cdl-questions.json', 'genai-questions.json', 'nlm-questions.json', 'gcloud-questions.json'];
const base = new URL('../../data/', import.meta.url);

const ASSERT = ['必ず', '全て', 'すべて', '絶対', '決して', 'のみ', '一切', '常に', '完全に', '全く', 'どんな場合でも', 'いかなる'];
const HEDGE = ['を含む', 'など', '場合がある', 'ことがある', '場合も', 'によっては', '一部', '主に', '等を', 'をはじめ'];
const hasAny = (s, words) => words.some(w => s.includes(w));
function bigrams(s) {
const t = String(s).replace(/[\s。、・「」『』（）():：;；?!？！]/g, '');
const set = new Set();
for (let i = 0; i < t.length - 1; i++) set.add(t.slice(i, i + 2));
return set;
}
function overlap(qset, c) {
const cs = bigrams(c);
let n = 0;
for (const g of cs) if (qset.has(g)) n++;
return cs.size? n / cs.size: 0;
}

let fail = false;
for (const f of FILES) {
const qs = JSON.parse(readFileSync(new URL(f, base), 'utf8'));
let single = 0, uniqLongest = 0;
const pos = {};
let aC = 0, aD = 0, nC = 0, nD = 0, hC = 0, hD = 0;
let kwTop = 0, kwN = 0;
let numN = 0, numMed = 0;
for (const q of qs) {
if (Array.isArray(q.answer) || q.multi) continue;
single++;
const ci = q.answer;
pos[ci] = (pos[ci] || 0) + 1;
const lens = q.choices.map(c => String(c).length);
const mx = Math.max(...lens);
if (lens[ci] === mx && lens.filter(x => x === mx).length === 1) uniqLongest++;
q.choices.forEach((c, i) => {
const a = hasAny(String(c), ASSERT), h = hasAny(String(c), HEDGE);
if (i === ci) { nC++; if (a) aC++; if (h) hC++;}
else { nD++; if (a) aD++; if (h) hD++;}
});
const qset = bigrams(q.question);
const ovs = q.choices.map(c => overlap(qset, c));
const omx = Math.max(...ovs);
if (ovs.filter(x => x === omx).length === 1) { kwN++; if (ovs[ci] === omx) kwTop++;}
const nums = q.choices.map(c => {
const m = String(c).match(/-?\d+(?:\.\d+)?/g);
return m? parseFloat(m[0]): null;
});
if (nums.length >= 3 && nums.every(x => x!== null)) {
const sorted = [...nums].sort((a, b) => a - b);
const rank = sorted.indexOf(nums[ci]);
numN++;
const isMed = (sorted.length === 4)? (rank === 1 || rank === 2): (rank === (sorted.length - 1) / 2);
if (isMed) numMed++;
}
}
const lenRate = single? uniqLongest / single: 0;
const aDiff = nC && nD? (aC / nC - aD / nD): 0;
const hDiff = nC && nD? (hC / nC - hD / nD): 0;
const kwRate = kwN? kwTop / kwN: 0;
const numRate = numN? numMed / numN: 0;
const checks = [
[`length uniquely-longest=${uniqLongest}/${single} rate=${(lenRate * 100).toFixed(1)}%`, lenRate <= 0.40, 'FAIL(>40%)'],
[`assertive correct=${(100 * aC / nC).toFixed(1)}% distractor=${(100 * aD / nD).toFixed(1)}% diff=${(aDiff * 100).toFixed(1)}pt`, Math.abs(aDiff) <= 0.05, 'FAIL(|diff|>5pt)'],
[`hedge correct=${(100 * hC / nC).toFixed(1)}% distractor=${(100 * hD / nD).toFixed(1)}% diff=${(hDiff * 100).toFixed(1)}pt`, Math.abs(hDiff) <= 0.05, 'FAIL(|diff|>5pt)'],
[`keyword max-overlap-correct=${kwTop}/${kwN} rate=${(kwRate * 100).toFixed(1)}%`, kwRate <= 0.40, 'FAIL(>40%)'],
[`numeric median-correct=${numMed}/${numN}${numN >= 10? ` rate=${(numRate * 100).toFixed(1)}%`: ' (n<10, informational)'}`, numN < 10 || (numRate <= 0.80 && numRate >= 0.20), 'FAIL(median skew)'],
];
console.log(`${f}: single=${single} positions=${JSON.stringify(pos)}`);
for (const [label, ok, failLabel] of checks) {
if (!ok) fail = true;
console.log(` ${label} ${ok? 'PASS': failLabel}`);
}
}
process.exit(fail? 1: 0);
