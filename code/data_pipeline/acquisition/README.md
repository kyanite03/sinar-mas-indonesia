# Acquisition (Agent 1): getting the raw data

This stage collects the official source files into `raw_data/`. It does not clean, analyse or interpret anything. The cleaning scripts in `src/cleaning/` read from here.

| File | What it does |
|---|---|
| `download_sources.py` | Re-downloads the 27 published files (JSA, ABS, DEWR, Home Affairs report) into `raw_data/<source>/`, unchanged. Standard library only. Files already present are skipped, and a URL that has moved is reported without stopping the run. |
| `browser_capture.js` | The browser-console snippets used to capture the four sources that are web pages or APIs, not files: the Home Affairs occupation list, the Workforce Australia vacancy API, SEEK search pages and Your Career profile pages. |

```bash
python3 src/acquisition/download_sources.py        # creates raw_data/ in the repo root
```

The four page/API captures can't be re-run from a script. Paste the matching function from `browser_capture.js` into the browser console on that site. Captures were small: page 1 per keyword on SEEK, pages 1–3 on Workforce Australia, with pauses between requests.

**Capture dates:** 25–26 November 2026. Government sites replace files when they publish a new release, so a re-run now may fetch newer data, or report a moved URL. The original raw files are kept outside the repository (about 165 MB). `docs/RAW_DATA_SOURCES.md` lists every file.
