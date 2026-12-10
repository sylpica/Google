import { chromium } from 'playwright';
import http from 'http';
import { readFile } from 'fs/promises';
import { extname } from 'path';
const root = '/home/hatch/workspace/google-cloud-master/app';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.pdf': 'application/pdf', '.png': 'image/png', '.json': 'application/json' };
const srv = http.createServer(async (req, res) => { try { let p = decodeURIComponent(req.url.split('?')[0]); if (p === '/') p = '/index.html'; const data = await readFile(root + p); res.writeHead(200, { 'Content-Type': types[extname(p)] || 'application/octet-stream' }); res.end(data); } catch { res.writeHead(404); res.end(); } });
await new Promise(r => srv.listen(8947, r));
const b = await chromium.launch();
const page = await b.newPage({ viewport: { width: 375, height: 812 } });
const errs = []; page.on('pageerror', e => errs.push(String(e)));
const ok = (name, cond) => console.log(name + ':', cond ? 'PASS' : 'FAIL');
await page.goto('http://127.0.0.1:8947/');
await page.waitForTimeout(900);
await page.locator('[data-mode="cdl"]').click(); await page.waitForTimeout(300);
await page.getByRole('button', { name: '問題演習', exact: true }).click(); await page.waitForTimeout(400);

// 1. practice setup has the bookmark-only chip
ok('practice BM chip exists', await page.locator('[data-pf="BM"]').count() === 1);
// 2. course quiz filter chips exist
ok('quiz filter chips exist', await page.locator('[data-qfilter]').count() === 4);
// 3. with no bookmarks, BM quiz filter disables all start buttons and shows 対象 0問
await page.locator('[data-qfilter="BM"]').click(); await page.waitForTimeout(300);
const bmText = await page.locator('body').innerText();
ok('BM filter shows 対象 0問', /対象 0問／全\d+問/.test(bmText));
const enabledStarts = await page.locator('[data-quiz]:not([disabled])').count();
ok('BM filter disables quiz starts', enabledStarts === 0);
// 4. TODO filter on fresh state = full counts, start enabled
await page.locator('[data-qfilter="TODO"]').click(); await page.waitForTimeout(300);
const todoText = await page.locator('body').innerText();
ok('TODO filter counts match full', /対象 (\d+)問／全\1問/.test(todoText));
// 5. start first quiz (ALL), bookmark Q1, finish -> BM filter then shows 対象 1問 and runs 1 question
await page.locator('[data-qfilter="ALL"]').click(); await page.waitForTimeout(300);
await page.locator('[data-quiz]').first().click(); await page.waitForTimeout(400);
await page.locator('#bm-toggle').click(); await page.waitForTimeout(300);
await page.locator('#finish').click(); await page.waitForTimeout(400);
await page.locator('#back-setup').click(); await page.waitForTimeout(400);
await page.locator('[data-qfilter="BM"]').click(); await page.waitForTimeout(300);
const bmText2 = await page.locator('body').innerText();
ok('BM filter shows 対象 1問 after bookmark', /対象 1問／全\d+問/.test(bmText2));
await page.locator('[data-quiz]:not([disabled])').first().click(); await page.waitForTimeout(400);
const runText = await page.locator('body').innerText();
ok('BM quiz session runs exactly 1 question', /1 \/ 1 問/.test(runText));
await page.locator('#finish').click(); await page.waitForTimeout(300);
await page.locator('#back-setup').click(); await page.waitForTimeout(400);
// 6. practice BM chip narrows the start count to the bookmarked (non-quizOnly) question if it is a regular question
await page.locator('[data-pf="BM"]').click(); await page.waitForTimeout(300);
const pText = await page.locator('body').innerText();
const m = pText.match(/スタート（(\d+)問）/);
console.log('practice BM start count:', m ? m[1] : 'not found', '(1 expected when the bookmarked quiz question is a regular bank question)');
console.log('pageerrors:', errs.length, errs.slice(0, 3));
await b.close(); srv.close();
