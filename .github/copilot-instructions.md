# FSASPB — Copilot Root Context

## Project
Official website of **Федерация спортивной акробатики Санкт-Петербурга** (ФСАСПБ).
Single-page static site (`index.html`) published to GitHub Pages.

- **Domain**: `fsaspb.ru` / `www.fsaspb.ru`
- **Live URL**: `https://fsaspb.ru`
- **Repo**: `github.com/dotursul/acro-scale-fsaspb`

## Tech Stack
| Layer | Technology |
|-------|-----------|
| Markup | Single `index.html` (HTML5, embedded CSS + JS) |
| Hosting | GitHub Pages (`fsaspb.ru`, Actions workflow `pages.yml`) |
| DNS | REG.RU (`ns1.reg.ru`, `ns2.reg.ru`) |
| TLS | GitHub-managed certificate |
| Assets | Local `logos/` and `news/` files copied into `_site` |
| Analytics | Yandex.Metrika (ID not yet set in CONFIG) |
| Deploy | `python scripts/build_pages.py`, then push to `main` |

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
5. **No site frameworks**: The public site stays vanilla HTML/CSS/JS. `scripts/build_pages.py` only copies the public manifest into `_site`.
6. **Deploy via GitHub Pages**: Push validated changes to `main`. Do not deploy with `yc storage`.
7. **Security**: Never commit credentials, API keys, or service account keys. GitHub auth stays in the OS credential store via `gh`.
8. **SEO tags**: Always keep `<title>`, `<meta description>`, Open Graph, Twitter Card, and JSON-LD schema in sync with CONFIG.

## Verify Commands
```powershell
python scripts/build_pages.py
gh run list --workflow pages.yml --limit 5
curl.exe -IL https://fsaspb.ru/
```

Former Yandex Cloud resource notes remain in `docs/infrastructure/yandex-cloud.md` and are not the production path.

## Docs Map
| Doc | What it covers |
|-----|---------------|
| [docs/INDEX.md](docs/INDEX.md) | Navigation hub + routing table |
| [docs/architecture/site-structure.md](docs/architecture/site-structure.md) | index.html internal architecture |
| [docs/infrastructure/yandex-cloud.md](docs/infrastructure/yandex-cloud.md) | Cloud setup, buckets, DNS, cert, CDN plan |
| [docs/seo/checklist.md](docs/seo/checklist.md) | SEO & search engine discoverability |
| [docs/dev/deploy.md](docs/dev/deploy.md) | Deployment workflow |
| [docs/dev/improvement-plan.md](docs/dev/improvement-plan.md) | Prioritized improvement roadmap |
