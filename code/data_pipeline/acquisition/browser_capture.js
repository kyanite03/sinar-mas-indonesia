// Browser-console snippets used on 25 Nov 2026 to capture the four sources that are web pages
// or APIs rather than downloadable files. Each one was pasted into the browser's developer
// console while on the named site. Each saves its result as a file via the browser's
// downloader. Output is verbatim: no parsing or cleaning.
// The workspace used for the project could not reach these sites from a script, so the
// capture ran in a normal browser. Captured volumes were small: page 1 of results (SEEK) or
// pages 1-3 (Workforce Australia) per keyword, with pauses between requests.

const save = (obj, name) => {
  const blob = new Blob([typeof obj === "string" ? obj : JSON.stringify(obj)], { type: "application/json" });
  const a = Object.assign(document.createElement("a"), { href: URL.createObjectURL(blob), download: name });
  document.body.appendChild(a); a.click(); a.remove();
};
const sleep = ms => new Promise(r => setTimeout(r, ms));

const KEYWORDS = {
  aged_care_healthcare: ["aged care worker", "personal care worker", "disability support worker", "assistant in nursing"],
  construction: ["carpenter", "bricklayer", "construction labourer", "concreter", "plumber", "electrician"],
  agriculture_horticulture: ["farm hand", "fruit picker", "horticulture worker", "livestock farm worker"],
  manufacturing: ["process worker", "factory hand", "welder", "machine operator"],
  meat_processing: ["meat processing", "boner slicer", "abattoir", "meat packer"],
  hospitality: ["kitchen hand", "chef", "cook", "housekeeper"],
};

// 1. Home Affairs combined skilled occupation list (714 records).
//    Page: https://immi.homeaffairs.gov.au/visas/working-in-australia/skill-occupation-list
//    The full table is embedded in the page as JSON in a hidden form field.
async function captureHomeAffairs() {
  const v = document.getElementById("ctl00_PlaceHolderMain_PageJSONDataHiddenField_Input").value;
  save(v, "homeaffairs_skilled_occupation_list_combined_2026-11-25.json");
}

// 2. Workforce Australia public vacancy API, pages 1-3 per keyword, one file per sector.
//    Page: https://www.workforceaustralia.gov.au/individuals/jobs/search
async function captureWorkforceAustralia() {
  for (const [sector, words] of Object.entries(KEYWORDS)) {
    const bundle = { source: "https://www.workforceaustralia.gov.au/api/v1/global/vacancies/",
                     retrieved: new Date().toISOString(), sector, queries: [] };
    for (const k of words) {
      const pages = [];
      for (let p = 1; p <= 3; p++) {
        const url = `/api/v1/global/vacancies/?searchText=${encodeURIComponent(k)}&pageNumber=${p}`;
        const r = await fetch(url);
        if (!r.ok) { pages.push({ url, status: r.status }); break; }
        const j = await r.json(); pages.push({ url, response: j });
        if (!j.results || j.results.length < j.pageSize) break;
        await sleep(400);
      }
      bundle.queries.push({ keyword: k, pages });
    }
    save(bundle, `workforce_australia_vacancies_${sector}_2026-11-25.json`);
  }
}

// 3. SEEK: raw HTML of search-results page 1 per keyword, one file per sector.
//    Page: https://au.seek.com (any page)
async function captureSeek() {
  for (const [sector, words] of Object.entries(KEYWORDS)) {
    const bundle = { source: "https://au.seek.com", retrieved: new Date().toISOString(), sector,
                     note: "Raw HTML of SEEK search results page 1 per keyword", pages: [] };
    for (const k of words) {
      const u = "/" + k.replace(/ /g, "-") + "-jobs";
      const r = await fetch(u);
      bundle.pages.push({ keyword: k, url: "https://au.seek.com" + u, status: r.status, html: await r.text() });
      await sleep(1500);
    }
    save(bundle, `seek_search_results_${sector}_2026-11-25.json`);
  }
}

// 4. Your Career occupation profiles: visible text of each rendered profile page (36 occupations).
//    Page: https://www.yourcareer.gov.au (any page). Profile URLs need the slug; the full
//    code/slug list is in https://www.yourcareer.gov.au/sitemap.xml.
const PROFILES = ["423111/aged-and-disabled-carer", "423312/nursing-support-worker", "423313/personal-care-assistant",
  "331111/bricklayer", "331212/carpenter", "334111/plumber-general", "341111/electrician-general",
  "821111/builders-labourer", "821211/concreter", "333411/wall-and-floor-tiler", "322313/welder-first-class",
  "322311/metal-fabricator", "841211/fruit-and-nut-farm-worker", "841212/fruit-and-nut-picker",
  "841214/vegetable-farm-worker", "841511/beef-cattle-farm-worker", "841512/dairy-cattle-farm-worker",
  "841513/mixed-livestock-farm-worker", "841611/mixed-crop-and-livestock-farm-worker", "841412/nursery-hand-horticulture",
  "839999/factory-process-worker-not-covered-elsewhere", "832211/product-assembler", "839111/metal-engineering-process-worker",
  "711999/machine-operator-not-covered-elsewhere", "721311/forklift-driver", "831211/meat-boner-and-slicer",
  "831212/slaughterer", "831311/meat-process-worker", "832114/meat-packer", "351211/butcher-and-smallgoods-maker",
  "831312/poultry-process-worker", "351311/chef", "351411/cook", "851311/kitchenhand", "811411/commercial-housekeeper",
  "431511/waiter"];
async function captureYourCareer() {
  const records = [];
  for (const p of PROFILES) {
    const f = Object.assign(document.createElement("iframe"), { src: "/occupations/" + p });
    f.style.cssText = "width:1200px;height:800px;position:fixed;left:-5000px";
    document.body.appendChild(f);
    await new Promise(r => { f.onload = r; setTimeout(r, 15000); });
    let t = "";
    for (let i = 0; i < 24; i++) {          // wait for the single-page app to render
      await sleep(500); t = f.contentDocument.body.innerText;
      if (/Learn more about this data/.test(t) && /at a glance/i.test(t) && t.length > 4000) break;
    }
    await sleep(1000); t = f.contentDocument.body.innerText;
    records.push({ code: p.split("/")[0], url: "https://www.yourcareer.gov.au/occupations/" + p,
                   title: f.contentDocument.title, retrieved: new Date().toISOString(), page_text: t });
    f.remove();
  }
  save({ source: "https://www.yourcareer.gov.au/occupations/", note: "Rendered visible page text per occupation profile", records },
       "your_career_occupation_profiles_2026-11-25.json");
}
