// Bias gate: recomputes answer-length / position tallies from the real question bank.
// Fails (exit 1) if, for any file, the correct answer is the uniquely longest choice
// in more than 40% of single-answer questions.
import { readFileSync } from 'fs';
const FILES = ['cdl-questions.json', 'genai-questions.json', 'nlm-questions.json', 'gcloud-questions.json'];
const base = new URL('../../data/', import.meta.url);
let fail = false;
for (const f of FILES) {
  const qs = JSON.parse(readFileSync(new URL(f, base), 'utf8'));
  let single = 0, uniqLongest = 0;
  const pos = {};
  for (const q of qs) {
    if (Array.isArray(q.answer) || q.multi) continue;
    single++;
    pos[q.answer] = (pos[q.answer] || 0) + 1;
    const lens = q.choices.map(c => String(c).length);
    const mx = Math.max(...lens);
    if (lens[q.answer] === mx && lens.filter(x => x === mx).length === 1) uniqLongest++;
  }
  const rate = single ? uniqLongest / single : 0;
  const ok = rate <= 0.40;
  if (!ok) fail = true;
  console.log(`${f}: single=${single} uniquely-longest=${uniqLongest} rate=${(rate * 100).toFixed(1)}% positions=${JSON.stringify(pos)} ${ok ? 'PASS' : 'FAIL(>40%)'}`);
}
process.exit(fail ? 1 : 0);
