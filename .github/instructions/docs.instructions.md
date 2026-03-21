---
applyTo: "docs/**"
---

# Documentation Instructions

## Structure
```
docs/
├─ INDEX.md                           ← Navigation hub, routing table
├─ architecture/
│  └─ site-structure.md               ← index.html internals
├─ infrastructure/
│  └─ yandex-cloud.md                 ← Cloud setup, DNS, buckets, cert, CDN
├─ seo/
│  └─ checklist.md                    ← SEO & discoverability checklist
└─ dev/
   ├─ deploy.md                       ← Deployment workflow
   └─ improvement-plan.md             ← Prioritized roadmap
```

## Rules
- Every doc has a `last-updated: YYYY-MM-DD` field in the first 5 lines
- Use Markdown headings consistently: `# Title`, `## Section`, `### Subsection`
- When code changes affect a doc's subject, update the doc in the same commit
- Cross-reference using relative links: `[deploy](../dev/deploy.md)`
- Keep Russian language for user-facing docs; English is acceptable for technical docs

## When to Update
| If you changed... | Update this doc |
|---|---|
| CONFIG object fields | `architecture/site-structure.md` |
| Bucket/DNS/cert settings | `infrastructure/yandex-cloud.md` |
| Deploy process or tasks.json | `dev/deploy.md` |
| SEO meta tags, sitemap, robots.txt | `seo/checklist.md` |
| Any structural improvement | `dev/improvement-plan.md` (mark completed) |
| Any of the above | `INDEX.md` routing table if new docs added |

## Forbidden
- ❌ Don't rewrite entire docs for style — surgical edits only
- ❌ Don't add docs that duplicate information already in copilot-instructions.md
- ❌ Don't remove the `last-updated` marker
