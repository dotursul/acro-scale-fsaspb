# Improvement Plan — Prioritized Roadmap
> last-updated: 2026-06-09

## Priority Tiers

### 🔴 P0 — Critical (do first)

| # | Task | Status | Impact | Doc |
|---|---|---|---|---|
| 1 | **Fix SEO meta tags** — OG image/url, Twitter image, canonical | ✅ | Fixed social sharing, correct indexing signals | [seo/checklist.md](../seo/checklist.md) |
| 2 | **Create & deploy `robots.txt`** with Sitemap + Host directives | ✅ | Crawlers discover sitemap, Host signal for Yandex | [seo/checklist.md](../seo/checklist.md) |
| 3 | **Create & deploy `sitemap.xml`** | ✅ | Search engines know page structure | [seo/checklist.md](../seo/checklist.md) |
| 4 | **Add `<link rel="canonical">`** to `<head>` | ✅ | No duplicate content risk | [seo/checklist.md](../seo/checklist.md) |
| 5 | **Create & deploy `error.html`** — bucket references it but it doesn't exist | ⬜ | 404 visitors see raw XML error | [yandex-cloud.md](../infrastructure/yandex-cloud.md) |
| 6 | **Remove all spbacro.ru references** — stale domain in meta, JSON-LD, social links | ✅ | Consistent domain identity | [seo/checklist.md](../seo/checklist.md) |
| 7 | **Two-email model** — team@fsaspb.ru + info@fsaspb.ru with labels | ✅ | Correct contact info | [site-structure.md](../architecture/site-structure.md) |
| 8 | **Add geo meta tags** — `geo.region=RU-SPE`, `geo.placename=Санкт-Петербург` | ✅ | Local SEO boost | [seo/checklist.md](../seo/checklist.md) |
| 9 | **Fix JSON-LD address** — real address from CONFIG, postalCode | ✅ | Correct structured data | [seo/checklist.md](../seo/checklist.md) |
| 10 | **Normalize CONFIG.seo.SITE_URL** to `https://www.fsaspb.ru` | ✅ | Consistent signals to search engines | [seo/checklist.md](../seo/checklist.md) |

### 🟡 P1 — Important (do soon)

| # | Task | Status | Impact | Doc |
|---|---|---|---|---|
| 11 | **Register in Yandex.Webmaster** — verify site, submit sitemap, set region to SPb | ⬜ | No Yandex visibility data | [seo/checklist.md](../seo/checklist.md) |
| 12 | **Set up Yandex.Metrika** — get counter ID, set `CONFIG.metrika.METRIKA_ID` | ⬜ | No analytics, no behavioral data in Webmaster | [seo/checklist.md](../seo/checklist.md) |
| 13 | **Add favicon** — optimized PNGs (192×192, 32×32) + apple-touch-icon, deployed to bucket | ✅ | Tab icon + search result branding | [seo/checklist.md](../seo/checklist.md) |
| 14 | **Fill social URLs** — VK, Telegram, YouTube pages for CONFIG.social | ⬜ | JSON-LD `sameAs` is empty, no social signals | [site-structure.md](../architecture/site-structure.md) |

### 🟢 P2 — Enhancements (when ready)

| # | Task | Status | Impact | Doc |
|---|---|---|---|---|
| 15 | **Configure CDN** — Yandex Cloud CDN for static assets (images/logos) | ⬜ | Faster page loads, reduced storage egress | [yandex-cloud.md](../infrastructure/yandex-cloud.md) |
| 16 | **Enable bucket versioning** — safety net for rollbacks | ⬜ | Can recover from bad deploys | [deploy.md](deploy.md) |
| 17 | **Update yc CLI** — current 0.141.0, latest 0.201.0 | ⬜ | New features, bug fixes | [yandex-cloud.md](../infrastructure/yandex-cloud.md) |
| 18 | **Create branded OG image** — 1200×630px with logo + org name | ⬜ | Better social media previews | [seo/checklist.md](../seo/checklist.md) |
| 19 | **Google Search Console** — verify, submit sitemap | ⬜ | Google visibility + data | [seo/checklist.md](../seo/checklist.md) |
| 20 | **Cleanup typo DNS zone** — `fsasbp.ru` zone exists, probably unused | ⬜ | Tidier infrastructure | [yandex-cloud.md](../infrastructure/yandex-cloud.md) |
| 21 | **Add `preconnect` hints** — for `storage.yandexcloud.net` | ⬜ | Faster image loading | [site-structure.md](../architecture/site-structure.md) |

### 🔵 P3 — Future

| # | Task | Status | Impact | Doc |
|---|---|---|---|---|
| 22 | **GitHub Actions CI** — validate HTML, check forbidden patterns, auto-deploy on push | ⬜ | Automated quality gates | — |
| 23 | **Performance audit** — Lighthouse, WebPageTest | ⬜ | Quantified performance baseline | — |
| 24 | **Structured data expansion** — `Event`, `Place` schemas for competitions | ⬜ | Rich search results | [seo/checklist.md](../seo/checklist.md) |
| 25 | **Image optimization** — WebP conversion, lazy loading for logos | ⬜ | Smaller payloads (news images already use `loading="lazy"`) | [site-structure.md](../architecture/site-structure.md) |
| 27 | **News section** — `CONFIG.news` with cards, expandable text, photo gallery | ✅ | Competition results published on homepage | [site-structure.md](../architecture/site-structure.md) |
| 26 | **Privacy page** — create `privacy.html`, deploy | ⬜ | CONFIG.links.PRIVACY_URL currently points to nonexistent file | — |

## Quick Wins (< 15 min each)
- Create error.html (task #5)
- Add preconnect hints (task #21)

## Dependencies
- Tasks #11, #12 require Yandex account access (webmaster.yandex.ru, metrika.yandex.ru)
- Task #15 (CDN) should follow task #14 (fill social URLs)
- Task #19 (Google) should follow tasks #2, #3 (robots.txt, sitemap.xml) — already done
