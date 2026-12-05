---
applyTo: "index.html"
---

# index.html — Site Code Instructions

## Structure (top → bottom)
1. HTML comment block: customization guide
2. `<head>`: SEO meta, Open Graph, Twitter Card, JSON-LD, `<style>`
3. `<body>`:
   - `<script>` CONFIG block — all customizable values
   - a11y bar → header → hero → news → quick-actions → footer
   - `<script>` IIFE — initialization logic

## CONFIG Object Rules
- ALL user-facing text, URLs, contacts, image paths come from CONFIG
- `initFromConfig()` reads CONFIG and applies to DOM via `getElementById`
- When adding a new CONFIG field: add to CONFIG object → add DOM binding in `initFromConfig()` → add fallback HTML
- PHONES is an array of `{ number, label }` objects — handle iteration, not a single string
- News content lives in `CONFIG.news.items` — rendered by `renderNewsSection()` / `createNewsCard()`, not hardcoded in HTML

## CSS Rules
- Use CSS custom properties (`:root` variables) for all colors
- High-contrast mode: `[data-hc="true"]` overrides variables
- Glassmorphism: `--glass-bg`, `--glass-blur`, `--glass-border`
- Mobile breakpoint: `@media (max-width: 768px)`
- Always use `var(--transition)` for transitions
- Keep all styles inside the single `<style>` block. No external CSS.

## JS Rules
- All JS inside single IIFE in the closing `<script>` block
- Functions: `initFromConfig`, `renderNewsSection`, `createNewsCard`, `initSiteSearch`, `initAccessibility`, `initNavObserver`, `initMetrika`
- Use vanilla DOM APIs only. No jQuery, no frameworks.
- IntersectionObserver for nav show/hide (not scroll events)
- Respect `prefers-reduced-motion` and `[data-no-motion="true"]`

## Forbidden Patterns
- ❌ Hardcoding text/URLs/contacts outside CONFIG
- ❌ Adding `<link rel="stylesheet">` or `<script src="...">`
- ❌ Using `document.write()` or `eval()`
- ❌ Inline `onclick`/`onload` handlers (use `addEventListener`)
- ❌ Removing ARIA labels, `role` attributes, or semantic HTML elements
- ❌ Breaking the a11y bar or high-contrast mode

## SEO Checklist (when editing)
- Keep `<title>`, `<meta description>`, OG tags, Twitter tags, JSON-LD in sync
- JSON-LD `@type: SportsOrganization` must match CONFIG contacts/social
- Maintain semantic heading hierarchy: single `<h1>` in hero, `<h2>` for sections
