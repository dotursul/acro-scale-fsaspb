# index.html — Internal Architecture
> last-updated: 2026-03-21

## Favicon
- `<link rel="icon" sizes="192x192">` → `logos/favicon-192.png` (30 KB)
- `<link rel="icon" sizes="32x32">` → `logos/favicon-32.png` (2 KB)
- `<link rel="apple-touch-icon" sizes="180x180">` → `logos/favicon-192.png`
- Source: resized from original `logos/fsaspb.PNG` (1024×1024, 534 KB)

## File Layout (~2035 lines)

| Section | Lines (approx.) | Description |
|---|---|---|
| Comment block | 1–118 | Customizable elements reference |
| `<!DOCTYPE>` + `<head>` | 1089–1148 | Meta, SEO, OG, Twitter Card, Favicon |
| JSON-LD schema | 1150–1184 | `SportsOrganization` structured data |
| CSS: `:root` variables | 1159–1224 | Color palette, typography, sizing, effects |
| CSS: High-contrast | 1227–1235 | `[data-hc="true"]` overrides |
| CSS: A11y bar | 1318–1395 | Accessibility toolbar styles |
| CSS: Header + nav | 1396–1535 | Sticky header, glassmorphism nav, transitions |
| CSS: Hero | 1536–1638 | Hero section, CTA buttons, keyframes |
| CSS: Quick Actions | 1639–1790 | Card grid, hover effects |
| CSS: Footer | 1791–1957 | Contacts, partners, legal |
| CSS: Responsive | 1958–2020 | `@media (max-width: 768px)` |
| CONFIG object | 1251–1351 | All customizable values |
| HTML: a11y bar | 1352–1360 | Font size ± and contrast toggle |
| HTML: header | 1362–1479 | Logo, title, search, socials, nav |
| HTML: main | 1481–1681 | Hero + quick-actions sections |
| HTML: footer | 1684–1764 | Contacts, links, partners, legal |
| JS: IIFE | 1766–2035 | All initialization logic |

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
└─ hero
   └─ enableVideoHero, SLOGAN, CTA_PRIMARY_TEXT, CTA_SECONDARY_TEXT
```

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

### Functions Reference

| Function | Purpose |
|---|---|
| `initFromConfig()` | Maps CONFIG fields to DOM elements |
| `initNavObserver()` | Smart nav collapse on scroll via IntersectionObserver |
| `measureNavHeight()` | Calculates nav height, stores in `--nav-height` |
| `showNav()` / `hideNav()` | Toggle nav visibility + tabindex |
| `initAccessibility()` | Font size ±, high contrast, reduced motion with localStorage |
| `loadSettings()` | Restores a11y prefs from localStorage |
| `initMetrika()` | Injects Yandex.Metrika script if configured |
