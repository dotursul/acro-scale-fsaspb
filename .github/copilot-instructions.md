# FSASPB — Copilot Root Context

## Project
Official website of **Федерация спортивной акробатики Санкт-Петербурга** (ФСАСПБ).
Single-page static site (`index.html`) hosted on Yandex Cloud Object Storage.

- **Domain**: `fsaspb.ru` / `www.fsaspb.ru`
- **Live URL**: `https://www.fsaspb.ru`
- **Repo**: `github.com/dotursul/acro-scale-fsaspb`

## Tech Stack
| Layer | Technology |
|-------|-----------|
| Markup | Single `index.html` (HTML5, embedded CSS + JS) |
| Hosting | Yandex Cloud Object Storage (bucket `www.fsaspb.ru`) |
| DNS | Yandex Cloud DNS (zone `fsaspb.ru`) |
| TLS | Yandex Certificate Manager (Let's Encrypt managed cert) |
| Assets | Logo/images stored in same bucket under `/logos/` |
| CDN | **Not yet configured** — planned |
| Analytics | Yandex.Metrika (ID not yet set in CONFIG) |
| Deploy | `yc storage s3api put-object` via VS Code task |

## Architecture
```
index.html          — Full site (config → styles → markup → scripts)
  ├─ Favicon links  — 192×192, 32×32, apple-touch-icon → optimized PNGs in bucket
  ├─ CONFIG object  — All customizable values (links, contacts, images, SEO)
  ├─ <style>        — CSS variables, glassmorphism, responsive, a11y
  ├─ <body>         — Semantic HTML: a11y-bar → header → hero → actions → footer
  └─ <script>       — IIFE: initFromConfig → initAccessibility → initNavObserver → initMetrika
```

## Yandex Cloud Resources
| Resource | ID / Name | Notes |
|----------|-----------|-------|
| Cloud | `b1gam6e7mrqno57vd2td` | |
| Folder | `b1gfe727t4k71v5reu6r` (fsaspb) | |
| Bucket (main) | `www.fsaspb.ru` | website_settings: index.html, error.html |
| Bucket (redirect) | `fsaspb.ru` | Redirects → `https://www.fsaspb.ru` |
| Certificate | `fpq038pv1a70q4s08j1o` | Managed, covers both domains, expires 2026-06-08 |
| DNS Zone | `dnsbuk0ritkkmk95idqg` | `fsaspb.ru.` — ANAME + CNAME records |

## Non-Negotiable Rules
1. **Single-file architecture**: All site code stays in `index.html`. Do not split into separate CSS/JS files unless explicitly requested.
2. **CONFIG-driven**: All user-facing strings, URLs, contacts, images must come from the `CONFIG` object. Never hardcode values in HTML/JS.
3. **Accessibility first**: Always preserve the a11y bar, high-contrast mode, focus-visible outlines, semantic HTML, ARIA labels.
4. **Russian language**: All user-facing text is in Russian. Code comments can be in Russian or English.
5. **No frameworks/build tools**: Pure vanilla HTML/CSS/JS. No npm, no bundlers, no transpilers.
6. **Deploy via yc CLI**: Use the VS Code task `Deploy index.html to Yandex Cloud`. Never push directly to bucket via console.
7. **Security**: Never commit credentials, API keys, or service account keys. Yandex Cloud auth is via local `yc` CLI profile.
8. **SEO tags**: Always keep `<title>`, `<meta description>`, Open Graph, Twitter Card, and JSON-LD schema in sync with CONFIG.

## Verify Commands
```powershell
# Deploy to Yandex Cloud (VS Code task)
& "$env:USERPROFILE\yandex-cloud\bin\yc.exe" storage s3api put-object --bucket www.fsaspb.ru --key index.html --body index.html --content-type 'text/html; charset=utf-8'

# Check bucket status
& "$env:USERPROFILE\yandex-cloud\bin\yc.exe" storage bucket get --name www.fsaspb.ru --full

# Check certificate status
& "$env:USERPROFILE\yandex-cloud\bin\yc.exe" certificate-manager certificate get --id fpq038pv1a70q4s08j1o

# Check DNS records
& "$env:USERPROFILE\yandex-cloud\bin\yc.exe" dns zone list-records --id dnsbuk0ritkkmk95idqg
```

## Docs Map
| Doc | What it covers |
|-----|---------------|
| [docs/INDEX.md](docs/INDEX.md) | Navigation hub + routing table |
| [docs/architecture/site-structure.md](docs/architecture/site-structure.md) | index.html internal architecture |
| [docs/infrastructure/yandex-cloud.md](docs/infrastructure/yandex-cloud.md) | Cloud setup, buckets, DNS, cert, CDN plan |
| [docs/seo/checklist.md](docs/seo/checklist.md) | SEO & search engine discoverability |
| [docs/dev/deploy.md](docs/dev/deploy.md) | Deployment workflow |
| [docs/dev/improvement-plan.md](docs/dev/improvement-plan.md) | Prioritized improvement roadmap |
