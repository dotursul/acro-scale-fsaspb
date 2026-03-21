# SEO & Discoverability Checklist
> last-updated: 2026-03-21

## Current State

### ✅ Done
- [x] `<title>` tag with org name
- [x] `<meta name="description">` with site description
- [x] `<meta name="keywords">` with relevant Russian keywords
- [x] `<meta name="robots" content="index, follow">`
- [x] Open Graph tags (`og:type`, `og:title`, `og:description`, `og:image`, `og:url`, `og:locale`)
- [x] Twitter Card tags (`summary_large_image`)
- [x] JSON-LD `SportsOrganization` schema with address, phones, emails
- [x] Semantic HTML (`<header>`, `<main>`, `<footer>`, `<nav>`, `<section>`)
- [x] Heading hierarchy (h1 → h2 → h3)
- [x] Alt text on all images (partner logos)
- [x] Canonical domain redirect (fsaspb.ru → www.fsaspb.ru)
- [x] HTTPS enforced
- [x] Lang attribute (`lang="ru"`)
- [x] OG image URL — absolute URL from CONFIG.seo.OG_IMAGE
- [x] OG url — `https://www.fsaspb.ru`
- [x] Twitter image — absolute URL
- [x] `<link rel="canonical" href="https://www.fsaspb.ru/">`
- [x] `robots.txt` deployed to bucket
- [x] `sitemap.xml` deployed to bucket
- [x] Geo meta tags (`geo.region=RU-SPE`, `geo.placename=Санкт-Петербург`)
- [x] `CONFIG.seo.SITE_URL` normalized to `https://www.fsaspb.ru`
- [x] All `spbacro.ru` references removed
- [x] JSON-LD address uses real CONFIG.contacts.ADDRESS
- [x] Favicon: `<link rel="icon">` 192×192 + 32×32 + apple-touch-icon, optimized PNGs in bucket

### ⚠️ Issues to Fix
- [ ] **Social URLs empty**: `VK_URL`, `TG_URL`, `YOUTUBE_URL` are empty in CONFIG — JSON-LD `sameAs` is empty array
- [ ] **METRIKA_ID empty**: No analytics configured → no traffic data

### ❌ Missing
- [ ] Yandex.Webmaster verification meta tag or DNS TXT
- [ ] Google Search Console verification

## Action Items (Priority Order)

### P1 — Important for visibility
1. **Register in Yandex.Webmaster**: Add site, verify via DNS TXT or meta tag
2. **Register in Google Search Console**: Verify, submit sitemap
3. **Set up Yandex.Metrika**: Get counter ID, set `CONFIG.metrika.METRIKA_ID`

### P2 — Nice to have
5. **Create proper OG image**: 1200×630px branded card
6. **Consider adding `WebSite` JSON-LD** with `SearchAction` (if search implemented)
7. **Add social profile URLs** when VK/TG/YouTube pages exist

## Yandex-Specific SEO

- **Yandex.Webmaster**: https://webmaster.yandex.ru — primary tool for .ru domains
- **Host directive**: Yandex supports `Host:` in robots.txt (set to `https://www.fsaspb.ru`)
- **Yandex.Metrika**: Required for Yandex.Webmaster to show behavioral data
- **Turbo pages**: Not applicable (site is already fast/lightweight)
- **Regional targeting**: Set in Yandex.Webmaster → Site settings → Region = Санкт-Петербург
