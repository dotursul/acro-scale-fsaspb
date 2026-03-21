---
agent: "agent"
description: "Fix SEO issues: meta tags, robots.txt, sitemap.xml, canonical link"
tools: ["read_file", "replace_string_in_file", "create_file", "run_in_terminal"]
---

# Fix SEO Issues

Address items from `docs/seo/checklist.md`.

## Steps

1. **Read the checklist** — Open `docs/seo/checklist.md` and identify ⚠️ and ❌ items.

2. **Fix meta tags in `index.html`**:
   - OG image → absolute URL from CONFIG.seo.OG_IMAGE
   - OG url → CONFIG.seo.SITE_URL
   - Twitter image → same absolute URL
   - Add `<link rel="canonical" href="...">` in `<head>`

3. **Create `robots.txt`**:
   ```
   User-agent: *
   Allow: /
   Sitemap: https://www.fsaspb.ru/sitemap.xml
   Host: https://www.fsaspb.ru
   ```

4. **Create `sitemap.xml`** with current date.

5. **Deploy all changed/new files** to bucket.

6. **Update `docs/seo/checklist.md`** — mark completed items ✅.

7. **Update `docs/dev/improvement-plan.md`** — mark completed tasks ✅.
