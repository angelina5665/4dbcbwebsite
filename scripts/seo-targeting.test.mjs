import assert from "node:assert/strict";
import fs from "node:fs/promises";
import path from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const repo = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");

test("homepage targets current Malaysia result intent with useful internal links", async () => {
  const html = await fs.readFile(path.join(repo, "index.html"), "utf8");
  assert.match(html, /<title>4D Result Today Malaysia \| Magnum, Toto &amp; Da Ma Cai \| MY4D<\/title>/);
  assert.match(html, /<h1><a href="\/">4D RESULT TODAY MALAYSIA<\/a><\/h1>/);
  assert.match(html, /MY4D at my4d\.co/);
  for (const href of [
    "/magnum-4d-results/", "/sports-toto-4d-results/", "/da-ma-cai-results/",
    "/east-malaysia-4d-results/", "/past-results/", "/prize-history/",
    "/4d-prize-guide/", "/dictionary.html", "/play-guide/", "/methodology.html",
  ]) {
    const escaped = href.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    assert.match(html, new RegExp(`href="${escaped}"`));
  }
  assert.equal((html.match(/<h1\b/g) || []).length, 1);
  assert.doesNotMatch(html, /updated in real time|shortly after release/i);
});

test("Malay result page targets hari ini with provider links", async () => {
  const html = await fs.readFile(path.join(repo, "ms", "index.html"), "utf8");
  assert.match(html, /<title>Keputusan 4D Hari Ini Malaysia \| Magnum, Toto dan Da Ma Cai \| MY4D<\/title>/);
  assert.match(html, /<h1>Keputusan 4D Hari Ini Malaysia<\/h1>/);
  for (const href of ["/magnum-4d-results/", "/sports-toto-4d-results/", "/da-ma-cai-results/", "/east-malaysia-4d-results/"]) {
    assert.match(html, new RegExp(`href="${href}"`));
  }
  assert.equal((html.match(/<h1\b/g) || []).length, 1);
});

test("brand identity and freshness distinctions are explicit", async () => {
  const about = await fs.readFile(path.join(repo, "about.html"), "utf8");
  const methodology = await fs.readFile(path.join(repo, "methodology.html"), "utf8");
  assert.match(about, /About MY4D.*my4d\.co/s);
  assert.match(methodology, /Draw schedules and result update times/);
  assert.match(methodology, /provider's own draw date/);
  assert.match(methodology, /does not invent or label an upstream release timestamp/);
});

test("generated footers reinforce important discovered pages", async () => {
  for (const relative of ["magnum-4d-results/index.html", "sports-toto-4d-results/index.html", "east-malaysia-4d-results/index.html"]) {
    const html = await fs.readFile(path.join(repo, relative), "utf8");
    for (const href of ["/past-results/", "/4d-prize-guide/", "/dictionary.html", "/play-guide/"]) {
      assert.match(html, new RegExp(`href="${href}"`), `${relative} lacks ${href}`);
    }
  }
});

test("regional and Malay pages are reachable without JavaScript", async () => {
  for (const file of ["index.html", "ms/index.html"]) {
    const html = (await fs.readFile(path.join(repo, file), "utf8")).replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, "");
    const targets = ["sabah-88-4d-results", "sandakan-stc-4d-results", "special-cash-sweep-results"];
    if (file === "index.html") targets.push("ms");
    for (const slug of targets) {
      assert.ok(html.includes('<a href="/' + slug + '/"'), file + " missing " + slug);
      const page = await fs.readFile(path.join(repo, slug, "index.html"), "utf8");
      assert.ok(page.includes('rel="canonical" href="https://my4d.co/' + slug + '/"'));
      assert.match(page, /<title>[^<]+ \| MY4D<\/title>/);
    }
  }
});

test("Malay cards retain each provider's own draw number and history links", async () => {
  const { providers } = JSON.parse(await fs.readFile(path.join(repo, "results.json"), "utf8"));
  const html = await fs.readFile(path.join(repo, "ms/index.html"), "utf8");
  const cards = [...html.matchAll(/<article class="result-card">([\s\S]*?)<\/article>/g)];
  const keys = ["toto", "magnum", "damacai", "gd4d", "sabah88", "sandakan", "cashsweep"];
  assert.equal(cards.length, keys.length);
  keys.forEach((key, i) => {
    const number = providers[key].drawNo;
    if (number) assert.ok(cards[i][1].includes("Nombor cabutan: " + number + "</p>"), key);
    else assert.doesNotMatch(cards[i][1], /Nombor cabutan:/);
  });
  for (const page of [html, await fs.readFile(path.join(repo, "index.html"), "utf8")]) {
    assert.ok(page.includes('href="/prize-history/#coverage"'));
  }
});

test("archive descriptions agree with recorded boards and regional links are crawlable", async () => {
  const read = file => fs.readFile(path.join(repo, file), "utf8");
  const history = await read("past-results/index.html");
  const method = await read("methodology.html");
  for (const file of ["index.html", "ms/index.html", "past-results/index.html"]) {
    assert.match(await read(file), /<a href="\/west-malaysia-4d-results\/">/);
  }
  for (const date of ["2026-08-23", "2026-08-24", "2026-09-05", "2026-09-06"]) {
    const path = "/results/" + date + "/";
    const entry = history.split('href="' + path + '"')[1].split("</li>")[0];
    const page = await read("results/" + date + "/index.html");
    const headings = [...page.matchAll(/<h3[^>]*>(.*?)<\/h3>/g)].map(m => m[1].replace(/<[^>]+>/g, "")).join(" ");
    for (const name of ["Magnum", "Sports Toto", "Da Ma Cai", "Singapore Pools", "Sabah 88", "Sandakan", "Special Cash Sweep", "Grand Dragon"]) {
      assert.equal(entry.includes(name), headings.includes(name), date + " " + name);
    }
    if (date.startsWith("2026-08")) assert.ok(method.includes('href="' + path + '"'));
  }
});

test("worked examples lead to the matching archived draw and lookup tools", async () => {
  const archive = await fs.readFile(path.join(repo, "results/2026-09-06/index.html"), "utf8");
  for (const [slug, draw, numbers] of [
    ["magnum-4d-results", "419-26", ["0063", "0448", "0838"]],
    ["sports-toto-4d-results", "6182-26", ["9616", "4424", "0122", "0656"]],
    ["da-ma-cai-results", "6129-26", ["0694", "720 694"]],
    ["west-malaysia-4d-results", "419-26", ["6182-26", "6129-26"]],
    ["ms", "419-26", ["0063"]],
  ]) {
    const page = await fs.readFile(path.join(repo, slug, "index.html"), "utf8");
    for (const term of [draw, ...numbers]) {
      assert.ok(archive.includes(term) && page.includes(term), slug + " missing " + term);
    }
    for (const href of ["/results/2026-09-06/", "/past-results/", "/prize-history/"]) {
      assert.ok(page.includes('href="' + href + '"'), slug + " missing " + href);
    }
  }
});

test("East Malaysia examples link to the archived cards that support them", async () => {
  const read = slug => fs.readFile(path.join(repo, slug, "index.html"), "utf8");
  const archive = await read("results/2026-09-06");
  const region = await read("east-malaysia-4d-results");
  assert.ok(region.includes('href="/results/2026-09-06/"'));
  for (const [slug, draw, first, ...values] of [
    ["sabah-88-4d-results", "4248-26", "7864", "859"],
    ["sandakan-stc-4d-results", "113-26", "9208", "0113"],
    ["special-cash-sweep-results", "5341-26", "9125", "9285", "3319"],
  ]) {
    const page = await read(slug);
    const card = archive.split('<h3 class="provider-title">').find(part => part.includes('href="/' + slug + '/"'));
    assert.ok(page.includes('href="/results/2026-09-06/"'));
    assert.ok(region.includes(draw) && region.includes(first));
    for (const term of [draw, ...values]) assert.ok(card?.includes(term) && page.includes(term), slug + " missing " + term);
  }
});

test('provider and Malay search examples resolve to the intended historical prize', async () => {
  for (const [slug,key,number,tier] of [
    ['magnum-4d-results','magnum','0063','first'],
    ['sports-toto-4d-results','toto','0122','special'],
    ['da-ma-cai-results','damacai','0694','first']
  ]) {
    for (const route of [slug,'ms']) {
      const html = await fs.readFile(path.join(repo,route,'index.html'),'utf8');
      assert.ok(html.includes('/prize-history/#number='+number+'&amp;operator='+key));
    }
    const data = JSON.parse(await fs.readFile(path.join(repo,'assets/history/by-prefix',number.slice(0,2)+'.json'),'utf8'));
    assert.ok(data[number].some(([day,provider,,category])=>day==='2026-09-06' && provider===key && category===tier));
  }
});

test('native Malay title survives the language switcher', async () => {
  const {runInNewContext} = await import('node:vm');
  const script = await fs.readFile(path.join(repo,'assets/site-pages-locale.js'),'utf8');
  const title = (await fs.readFile(path.join(repo,'ms/index.html'),'utf8')).split('<title>')[1].split('</title>')[0];
  const rule = script.slice(script.indexOf('const nativeMalay'),script.indexOf(' : originalTitle;') + ' : originalTitle;'.length);
  const document = {title:'',querySelector:()=>({textContent:'Translated'})};
  runInNewContext(rule,{document,location:{pathname:'/ms/'},lang:'ms',originalTitle:title});
  assert.equal(document.title,title);
  runInNewContext(rule,{document,location:{pathname:'/ms/'},lang:'zh',originalTitle:title});
  assert.equal(document.title,'Translated | MY4D');
});

test('Malay and history pages load one current locale script before the theme fallback', async () => {
  for (const route of ['ms','prize-history']) {
    const page = await fs.readFile(path.join(repo,route,'index.html'),'utf8');
    assert.equal(page.split('/assets/site-locale.js').length,2);
    assert.ok(page.includes('data-site-locale-loader defer src="/assets/site-locale.js?v=20261224b"'));
    assert.ok(page.indexOf('data-site-locale-loader') < page.indexOf('/assets/theme.js'));
  }
});

test("public pages and translations use current MY4D branding", async () => {
  const sitemap = await fs.readFile(path.join(repo, "sitemap.xml"), "utf8");
  const files = ["404.html", "assets/site-locale.js", "assets/site-pages-locale.js"];
  for (const [, url] of sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)) {
    const page = new URL(url).pathname.slice(1);
    files.push(page === "" || page.endsWith("/") ? page + "index.html" : page);
  }
  assert.ok(files.includes("4d-prize-guide/index.html"));
  for (const file of files) {
    const source = await fs.readFile(path.join(repo, file), "utf8");
    assert.doesNotMatch(source, /4d\s*vip(?:\s*88)?(?![.\w])/i, file);
  }
});

test("homepage gives direct access to cards and keeps checker feedback beside the input", async () => {
  const html = await fs.readFile(path.join(repo, "index.html"), "utf8");
  const intro = html.slice(html.indexOf('<section class="seo-summary"'), html.indexOf('<div class="checker">'));
  for (const href of ["#app", "/prize-history/", "/ms/"]) assert.ok(intro.includes('href="' + href + '"'));
  assert.match(html, /<main [^>]*id="app"/);
  assert.equal((html.match(/id="checkmsg"/g) || []).length, 1);
  assert.match(html, /id="checknum" aria-describedby="checkmsg"[^<]*>[^<]*<button[^<]+<\/button><\/div>\s*<p id="checkmsg"[^>]*role="status"/);
  assert.ok(html.indexOf('aria-label="4D providers and past draws"') > html.indexOf('</main>'));
});
