import { chromium } from 'playwright';
import http from 'http';
import { readFile } from 'fs/promises';
import { extname } from 'path';
const root = '/home/hatch/workspace/google-cloud-master/app';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.pdf': 'application/pdf', '.png': 'image/png', '.json': 'application/json' };
const srv = http.createServer(async (req, res) => { try { let p = decodeURIComponent(req.url.split('?')[0]); if (p === '/') p = '/index.html'; const data = await readFile(root + p); res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' }); res.end(data); } catch { res.writeHead(404); res.end(); } });
await new Promise(r => srv.listen(8953, r));
const b = await chromium.launch();
const page = await b.newPage({ viewport: { width: 375, height: 812 } });
const errs = []; page.on('pageerror', e => errs.push(String(e)));
const ok = (name, cond, extra='') => console.log(name + ':', cond ? 'PASS' : 'FAIL', extra);
// Seed state: cdl-s1-001 correct, cdl-s1-002 wrong (attempts ok<n), cdl-s1-003 correct; bookmarks = [cdl-s1-002, cdl-s1-004]
await page.addInitScript(() => {
  const st = { mode: 'cdl',
    answers: { cdl: { 'cdl-s1-001': { selected: [0], correct: true }, 'cdl-s1-002': { selected: [0], correct: false }, 'cdl-s1-003': { selected: [0], correct: true } } },
    attempts: { cdl: { 'cdl-s1-001': { n: 1, ok: 1 }, 'cdl-s1-002': { n: 1, ok: 0 }, 'cdl-s1-003': { n: 1, ok: 1 } } },
    bookmarks: { cdl: ['cdl-s1-002', 'cdl-s1-004'] } };
  localStorage.setItem('google-cloud-master:state:v1', JSON.stringify(st));
});
await page.goto('http://127.0.0.1:8953/');
await page.waitForTimeout(900);
await page.getByRole('button', { name: '問題演習', exact: true }).click(); await page.waitForTimeout(400);
const startCount = async () => { const t = await page.locator('#pstart').innerText(); const m = t.match(/（(\d+)問）/); return m ? Number(m[1]) : -1; };
ok('default start count = 304', (await startCount()) === 304, 'got ' + await startCount());
// sections multi-select
await page.locator('[data-psec="S1"]').click(); await page.waitForTimeout(250);
ok('S1 only = 50', (await startCount()) === 50, 'got ' + await startCount());
await page.locator('[data-psec="S2"]').click(); await page.waitForTimeout(250);
ok('S1+S2 = 100', (await startCount()) === 100, 'got ' + await startCount());
await page.locator('[data-psec="S1"]').click(); await page.waitForTimeout(250);
ok('S2 only = 50', (await startCount()) === 50, 'got ' + await startCount());
await page.locator('[data-psec="ALL"]').click(); await page.waitForTimeout(250);
ok('sections reset = 304', (await startCount()) === 304, 'got ' + await startCount());
// state filters multi-select (union)
await page.locator('[data-pf="TODO"]').click(); await page.waitForTimeout(250);
ok('TODO only = 301', (await startCount()) === 301, 'got ' + await startCount());
await page.locator('[data-pf="BM"]').click(); await page.waitForTimeout(250);
ok('TODO+BM union = 302', (await startCount()) === 302, 'got ' + await startCount());
await page.locator('[data-pf="TODO"]').click(); await page.waitForTimeout(250);
ok('BM only = 2', (await startCount()) === 2, 'got ' + await startCount());
await page.locator('[data-pf="WEAK"]').click(); await page.waitForTimeout(250);
ok('BM+WEAK union = 2', (await startCount()) === 2, 'got ' + await startCount());
await page.locator('[data-pf="ALL"]').click(); await page.waitForTimeout(250);
ok('filters reset = 304', (await startCount()) === 304, 'got ' + await startCount());
// section x filter combination
await page.locator('[data-psec="S1"]').click(); await page.waitForTimeout(250);
await page.locator('[data-pf="TODO"]').click(); await page.waitForTimeout(250);
ok('S1 x TODO = 47', (await startCount()) === 47, 'got ' + await startCount());
await page.locator('[data-psec="ALL"]').click(); await page.waitForTimeout(200);
await page.locator('[data-pf="ALL"]').click(); await page.waitForTimeout(250);
// quiz all-courses start (filter ALL -> 75)
const quizAllLabel = await page.locator('[data-quizall]').innerText();
ok('quiz-all label shows 75', /（75問）/.test(quizAllLabel), quizAllLabel);
await page.locator('[data-quizall]').click(); await page.waitForTimeout(400);
let t = await page.locator('body').innerText();
ok('quiz-all session runs 75 questions', /1 \/ 75 問/.test(t));
ok('quiz-all session title shown', t.includes('コースクイズ全コース'));
await page.locator('#finish').click(); await page.waitForTimeout(300);
await page.locator('#back-setup').click(); await page.waitForTimeout(400);
// quiz all-courses with BM filter: expected = seeded bookmarks that appear in any quiz
const expected = await page.evaluate(() => {
  const bm = ['cdl-s1-002', 'cdl-s1-004'];
  const ids = window.APP_DATA.cdl.quizzes.flatMap(z => z.questionIds);
  return ids.filter(id => bm.includes(id)).length;
});
await page.locator('[data-qfilter="BM"]').click(); await page.waitForTimeout(300);
const bmLabel = await page.locator('[data-quizall]').innerText();
ok('quiz-all BM label matches expected', bmLabel.includes(`対象 ${expected}問／全75問`), bmLabel + ' expected ' + expected);
if (expected > 0) {
  await page.locator('[data-quizall]').click(); await page.waitForTimeout(400);
  t = await page.locator('body').innerText();
  ok('quiz-all BM session runs expected count', new RegExp(`1 \\/ ${expected} 問`).test(t));
}
console.log('pageerrors:', errs.length, errs.slice(0, 3));
await b.close(); srv.close();
