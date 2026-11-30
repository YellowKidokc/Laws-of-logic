# Atlas of Thinking Systems: sources

One row per system from the 146-system atlas (11 sections), with the best place to read each one, a backup, and an open-licence markdown copy where the licence allows it. Built 2026-11-30.

## Files

- `SOURCES.xlsx`: three sheets.
  - **Sources**: the 146 systems.
  - **Suggested additions**: 27 major systems missing from the atlas. These are kept out of the main list.
  - **Summary**: counts.
- `SOURCES.csv`: the Sources sheet as plain CSV (UTF-8), for scripts.
- `md/`: 142 markdown copies, named `TS-###_slug.md`. Each starts with a YAML header giving id, system, source URL, source title, whether it copies the best or the backup source, licence, and fetch date. The attribution line follows the header.

## Columns (Sources sheet / CSV)

| column | meaning |
|---|---|
| `id` | Fixed ID, TS-001 to TS-146, in atlas order. Use it as the join key from now on. |
| `section` | Atlas section, numbered 1 to 11. |
| `system` | System name as the atlas gives it. |
| `best_url` | Best single source. Preference order: SEP where an entry exists, then the canonical spec, handbook or original paper, then Wikipedia. |
| `source_type` | Kind of best source: SEP, IEP, Wikipedia, W3C spec, Official handbook, Official standard, Original paper, Original text or Open textbook. |
| `license` | Licence of `best_url`. |
| `copy_rights` | `open` means a full copy may be stored with attribution. `link only` means read and link it, but don't store a copy. |
| `why_best` | One line on why this source was picked. |
| `backup_url` | Second source. Usually the Wikipedia article when the best source is SEP. |
| `backup_license` | Licence of `backup_url`. |
| `flag` | Blank if fine. Otherwise it notes a miscategorisation, a duplicate or overlap, or an entry that is a technique or principle rather than a system. |
| `verified` | Date the URL was fetched and confirmed to load. Every best and backup URL was fetched; none were guessed. |
| `md_file` | Path of the markdown copy, or blank if there is no open copy. |
| `md_copy_of` | `best` or `backup`: which URL the markdown copy came from. |

"(check)" in a licence cell means the licence wasn't confirmed. Read the site's terms before copying from it.

## Feeding a scraper (Crawl4AI or similar)

1. Load `SOURCES.csv` and keep `id` with every URL, so scraped pages can be joined back.
2. **Already done:** rows with `md_file` filled have the open text in `md/`. You only need to scrape these if you want a fresher copy.
3. **For your own reading or local processing:** rows where `copy_rights` is `link only` (SEP, IEP, Cochrane, GRADE, the IR book, Ashby, BIPM, network science book) are free to read. Scrape these for private analysis only. Don't republish the text.
4. Scrape `best_url` first and fall back to `backup_url`. A few best URLs are PDFs:
   - Pearl r350
   - the NASA fault tree handbook
   - Ashby's *Introduction to Cybernetics*

   So use a crawler mode that handles PDFs.
5. Name the output by `id` (for example `TS-007.md`) so it lines up with `md/`.

Minimal Crawl4AI loop:

```python
import csv, asyncio
from crawl4ai import AsyncWebCrawler

rows = list(csv.DictReader(open("SOURCES.csv", encoding="utf-8")))

async def main():
    async with AsyncWebCrawler() as crawler:
        for r in rows:
            if r["md_file"]:
                continue  # open copy already saved
            res = await crawler.arun(url=r["best_url"])
            if not res.success and r["backup_url"]:
                res = await crawler.arun(url=r["backup_url"])
            if res.success:
                open(f"scraped/{r['id']}.md", "w", encoding="utf-8").write(res.markdown)

asyncio.run(main())
```

## Notes

- **Four systems have no open copy:**
  - Type Theory: SEP plus nLab.
  - Induction: two SEP entries.
  - Category Theory: SEP plus nLab.
  - ASPIC+: Taylor & Francis paper.
- **Shared Wikipedia pages:** some rows copy the same page. Dung's Framework, Abstract Argumentation and Bipolar Argumentation (TS-084, 085, 087) all copy "Argumentation framework". Counterfactual Reasoning and Counterfactual Analysis (TS-037, 075) both copy "Counterfactual conditional". The duplicates are flagged.
- **TRIZ:** the backup is the Genrikh Altshuller page. Wikipedia has no page that lists the 40 principles.
- **Redirects:** "Pareto analysis" redirects to "Pareto principle".
- **Licences to check:** arXiv 2003.02320, the ACM papers (Hoare, Cousot), the ASPIC+ paper, the Dung paper (Elsevier) and Pearl r350 are marked "check". Confirm these before storing copies.
