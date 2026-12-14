// Validate the generated data block of web-apps/RTO_offshore_footprint.html against the RTO CSVs.
// Usage: node validate_rto_webapp.js <repo root>
const fs = require('fs'), path = require('path'), assert = require('assert');
const root = process.argv[2];
const html = fs.readFileSync(path.join(root, 'web-apps/RTO_offshore_footprint.html'), 'utf8');

// minimal RFC 4180 parser
function parseCSV(txt) {
  const rows = []; let row = [], f = '', q = false;
  for (let i = 0; i < txt.length; i++) {
    const c = txt[i];
    if (q) { if (c === '"') { if (txt[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true;
    else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n' || c === '\r') { if (c === '\r' && txt[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; }
    else f += c;
  }
  if (f || row.length) { row.push(f); rows.push(row); }
  const [h, ...rest] = rows.filter(r => r.length > 1);
  return rest.map(r => Object.fromEntries(h.map((k, i) => [k, r[i] ?? ''])));
}
const rank = parseCSV(fs.readFileSync(path.join(root, 'data/outputs/rto/rto_partner_ranking.csv'), 'utf8'));
const sites = parseCSV(fs.readFileSync(path.join(root, 'data/market/rto_offshore_sites.csv'), 'utf8'));

// evaluate the generated block plus the page's own distance / Greater Jakarta code
const block = html.slice(html.indexOf('// BEGIN GENERATED DATA'), html.indexOf('// END GENERATED DATA'));
const line = re => { const m = html.match(re); assert(m, 'missing ' + re); return m[0]; };
const code = [line(/^const BSD=.*$/m), block, line(/^const km=.*$/m), line(/^const inJkt=.*$/m),
  line(/^const near=.*$/m), 'return {P,OFF,OCC,EV,near,inJkt,km,BSD};'].join('\n');
const { P, OFF, OCC, EV, near, inJkt } = new Function(code)();

let fails = 0; const ok = (cond, msg) => { if (!cond) { fails++; console.log('FAIL', msg); } };

// 19 providers, ranks and tiers as in the ranking CSV (rank order)
ok(P.length === 19, `provider count ${P.length} != 19`);
ok(P.length === rank.length, `provider count ${P.length} != ranking rows ${rank.length}`);
const byRank = [...rank].sort((a, b) => a.rank - b.rank);
byRank.forEach((r, i) => {
  const p = P[i];
  ok(p && p.r === +r.rank, `row ${i}: rank ${p && p.r} != ${r.rank} (${r.provider})`);
  ok(p && p.t === +r.tier, `row ${i}: tier ${p && p.t} != ${r.tier} (${r.provider})`);
});

// OCC marks (page column order; care fills both care columns) = marks derived from the CSV
const COLS = ['care', 'cook', 'care', 'mech', 'fitter', 'welder', 'carpenter', 'painter', 'chef'];
const mark = (r, k) => r[k + '_offshore'] === 'Y' ? '◆' : r[k + '_offshore'] === 'online' ? '◇' : r[k + '_status'] === 'Y' ? '✔' : '–';
byRank.forEach((r, i) => {
  const p = P[i], want = COLS.map(k => mark(r, k)).join('');
  ok(OCC[p.id] === want, `${p.id}: OCC ${OCC[p.id]} != CSV ${want}`);
  ok(Array.isArray(OFF[p.id]) && OFF[p.id].length === 2, `${p.id}: OFF entry missing`);
});
ok(Object.keys(OCC).length === 19, 'OCC has extra or missing providers');
const evWant = byRank.map((r, i) => r.ev_status === 'Y' ? P[i].id : null).filter(Boolean).sort();
ok(evWant.length > 0, 'no ev_status = Y rows in the ranking CSV');
ok(JSON.stringify([...EV].sort()) === JSON.stringify(evWant), `EV = ${EV} != CSV ${evWant}`);

// sites: every CSV row appears under its provider, with historical / off-map flags carried over
const pid = Object.fromEntries(P.map(p => [p.id, p]));
sites.forEach(s => {
  const p = pid[s.provider_id], o = p && p.s.find(x => x.n === s.site);
  ok(o, `site missing: ${s.provider_id} / ${s.site}`);
  if (!o) return;
  ok(!!o.h === (s.historical === '1'), `${s.provider_id} / ${s.site}: historical flag`);
  if (s.off_map === '1' || !s.site_lon) ok(o.om === 1, `${s.provider_id} / ${s.site}: should be off map`);
  ok(p.t === +s.tier && p.r === +s.rank, `${s.provider_id}: sites CSV rank/tier differ from page`);
});
// required flags from the revision
const site = (id, re) => pid[id].s.find(x => re.test(x.n));
ok(site('rmit', /Jakarta/).ix === 1 && site('rmit', /Jakarta/).h === 1 && /city-level/i.test(site('rmit', /Jakarta/).d), 'RMIT Jakarta: ix, h, city-level wording');
ok(/online/i.test(site('une', /Binawan/).d) && /online/i.test(pid.une.st), 'UNE: online in description and status');
for (const [id, re] of [['hol', /Muhammadiyah/], ['gor', /Butchery/], ['tq', /Ciputra/], ['tsa', /Bandung/], ['rmit', /Jakarta/]])
  ok(site(id, re).h === 1, `${id}: concluded site not hollow`);
P.filter(p => p.t === 5).forEach(p => p.s.forEach(s => ok(s.a === 1 && /^Advisory/.test(s.d), `${p.id} / ${s.n}: advisory flag or wording`)));
ok(!P.some(p => /Regional TAFE/.test(p.n)), 'WA regional TAFEs still listed');

// Greater Jakarta count, using the page's own inJkt and near code
const jk = near.map(p => p.id).sort();
ok(jk.length === 3, `Greater Jakarta count ${jk.length} != 3 (${jk})`);
ok(JSON.stringify(jk) === JSON.stringify(['gor', 'hol', 'une']), `Greater Jakarta providers ${jk}`);

console.log(`providers ${P.length}; tiers ${JSON.stringify(P.reduce((a, p) => (a[p.t] = (a[p.t] || 0) + 1, a), {}))}; ` +
  `sites ${P.reduce((n, p) => n + p.s.length, 0)}; Greater Jakarta: ${jk.join(', ')} (${jk.length})`);
console.log(fails ? `${fails} check(s) FAILED` : 'all checks passed');
process.exit(fails ? 1 : 0);
