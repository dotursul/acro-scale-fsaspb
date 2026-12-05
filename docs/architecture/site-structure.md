# index.html — Internal Architecture
> last-updated: 2026-12-05

## Favicon
- `<link rel="icon" sizes="192x192">` → `logos/favicon-192.png` (30 KB)
- `<link rel="icon" sizes="32x32">` → `logos/favicon-32.png` (2 KB)
- `<link rel="apple-touch-icon" sizes="180x180">` → `logos/favicon-192.png`
- Source: resized from original `logos/fsaspb.PNG` (1024×1024, 534 KB)

## File Layout (~2497 lines)

| Section | Lines (approx.) | Description |
|---|---|---|
| Comment block | 2–103 | Customizable elements reference |
| `<head>` | 105–1414 | Meta, SEO, OG, Twitter Card, Favicon, `<style>` |
| JSON-LD schema | 138–186 | `SportsOrganization` structured data |
| CSS: `:root` variables | 191–247 | Color palette, typography, sizing, effects |
| CSS: High-contrast | 248–379 | `[data-hc="true"]` overrides |
| CSS: A11y bar | 380–438 | Accessibility toolbar styles |
| CSS: Header + nav | 439–672 | Sticky header, glassmorphism nav, transitions |
| CSS: Hero | 673–827 | Hero section, CTA buttons, keyframes |
| CSS: Quick Actions | 828–977 | Card grid, hover effects |
| CSS: News | 979–1150 | News cards, expandable text, photo gallery |
| CSS: Footer | 1152–1326 | Contacts, partners, legal |
| CSS: Responsive | 1328–1399 | `@media (max-width: 768px)` |
| CONFIG object | 1421–1670 | All customizable values |
| HTML: a11y bar | 1723–1728 | Font size ± and contrast toggle |
| HTML: header | 1730–1837 | Logo, title, search, socials, nav |
| HTML: main | 1840–1949 | Hero + news + quick-actions sections |
| HTML: footer | 1951–1991 | Contacts, links, partners, legal |
| JS: IIFE | 1994–2489 | All initialization logic |

## CONFIG Object

```
CONFIG
├─ org.name / org.shortName
├─ images
│  ├─ LOGO_LIGHT_URL / LOGO_DARK_URL
│  ├─ HERO_IMAGE_URL / HERO_VIDEO_URL / HERO_VIDEO_POSTER
│  └─ PARTNER_LOGOS[]  → { src, alt, url }
├─ links
│  ├─ DOCUMENTS_URL, RULES_URL, ANTIDOPING_URL
│  ├─ COUNCIL_URL, CALENDAR_URL, CLUBS_URL
│  ├─ FEEDBACK_URL, PRIVACY_URL
├─ social
│  └─ VK_URL, TG_URL, YOUTUBE_URL       (currently empty)
├─ contacts
│  ├─ ADDRESS, INN, OGRN
│  ├─ EMAILS[]  → { address, label }
│  └─ PHONES[]  → { number, label }
├─ seo
│  └─ TITLE, DESCRIPTION, OG_IMAGE, SITE_URL
├─ metrika
│  └─ METRIKA_ID                          (currently empty)
├─ accessibility
│  └─ enableAccessibilityBar, defaultFontSize, disableAnimations
├─ news
│  ├─ SECTION_TITLE, SECTION_SUBTITLE
│  ├─ DETAILS_BUTTON_TEXT, GALLERY_TITLE, EMPTY_STATE
│  └─ items[]  → {
│       id, slug, title, date, dateLabel, lead, paragraphs[],
│       cover  → { src, alt, fit?, position?, background? },
│       gallery[] → { src, alt, fit?, position?, background? }
│     }
└─ hero
   └─ enableVideoHero, SLOGAN, CTA_PRIMARY_TEXT, CTA_SECONDARY_TEXT
```

### News items (current)

Ordered by recency (newest first). Images are local files under `news/<Folder>/` and are copied into the GitHub Pages artifact. The folder name keeps the Git-tracked case.

| slug | Event | dateLabel |
|---|---|---|
| `worldcup26` | 3rd World Cup stage, Burgas | 29-31 мая 2026 |
| `chrus26` | Russian Championship, Krasnoyarsk | 18-20 мая 2026 |
| `vahro` | Memorial tournament, Vakhrameev | 6-8 мая 2026 |
| `13-19` | Russian Juniors Championship | 17-20 апреля 2026 |

Source drafts live in `news/<FolderName>/text.md` with local images alongside.

## CSS Architecture

### Design Tokens (`:root`)
- **Colors**: 12 standard + 8 high-contrast variants
- **Typography**: system font stack (`Segoe UI`, `system-ui`, `Roboto`, …)
- **Spacing**: `--header-height: 140px`, `--border-radius: 12px / 20px`
- **Shadows**: `sm / md / lg / glow` presets
- **Glassmorphism**: `--glass-bg`, `--glass-border`, `--glass-blur: 12px`
- **Gradients**: hero, accent, card

### Responsive Strategy
- Single breakpoint: `768px`
- Header stacks vertically on mobile
- News grid collapses to single column
- News gallery collapses to single column
- Quick-actions grid collapses to single column
- Hero CTA buttons stack

### Accessibility Modes
| Mode | Trigger | CSS Selector |
|---|---|---|
| High contrast | `#hcToggle` button | `[data-hc="true"]` on `<body>` |
| No images | (planned) | `[data-no-images="true"]` |
| Link underlines | (planned) | `[data-underline-links="true"]` |
| Reduced motion | `prefers-reduced-motion` OR `data-no-motion` | `@media` + `[data-no-motion="true"]` |

## JavaScript Architecture

### Initialization Flow
```
DOMContentLoaded
  ├─ initFromConfig()      — Populate DOM from CONFIG
  ├─ initAccessibility()   — Restore a11y settings from localStorage
  ├─ initNavObserver()     — IntersectionObserver for nav show/hide
  └─ initMetrika()         — Inject Yandex.Metrika (if METRIKA_ID set)
```

### Key Patterns
- **IntersectionObserver** for nav: A sentinel `<div>` at top of page. When sentinel leaves viewport → hide nav; when it enters → show nav. No `scroll` event listeners.
- **Nav transitions**: 400ms show / 350ms hide, `ease-out` / `ease-in`, with `translateY(-8px)` slide.
- **Accessibility persistence**: `localStorage` keys: `a11y-font-size`, `a11y-hc`, `a11y-no-motion`.
- **Phone rendering**: CONFIG.contacts.PHONES → `<a href="tel:…">` links separated by commas.
- **Partner rendering**: CONFIG.images.PARTNER_LOGOS → `<a target="_blank" rel="noopener"><img></a>` in `.footer__partners-list`.
- **News rendering**: CONFIG.news.items → `<article>` cards with cover image, `<details>` disclosure for full text, and responsive gallery.

### Functions Reference

| Function | Purpose |
|---|---|
| `initFromConfig()` | Maps CONFIG fields to DOM elements |
| `renderNewsSection()` | Renders the news section from `CONFIG.news` |
| `createNewsCard()` | Builds one news card with lead, full text, and gallery |
| `initNavObserver()` | Smart nav collapse on scroll via IntersectionObserver |
| `measureNavHeight()` | Calculates nav height, stores in `--nav-height` |
| `showNav()` / `hideNav()` | Toggle nav visibility + tabindex |
| `initAccessibility()` | Font size ±, high contrast, reduced motion with localStorage |
| `loadSettings()` | Restores a11y prefs from localStorage |
| `initMetrika()` | Injects Yandex.Metrika script if configured |
