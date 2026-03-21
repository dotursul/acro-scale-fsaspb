---
agent: "agent"
description: "Update documentation after code changes to keep docs in sync with code"
tools: ["read_file", "replace_string_in_file", "create_file", "grep_search", "semantic_search"]
---

# Update Docs After Code Change

When code in `index.html` or infrastructure files changes, update the corresponding documentation.

## Steps

1. **Identify what changed** — Check the recent edits to `index.html` or other files.

2. **Map change to docs** — Use this table:
   | Changed area | Update this doc |
   |---|---|
   | CONFIG fields | `docs/architecture/site-structure.md` (CONFIG section) |
   | CSS variables / layout | `docs/architecture/site-structure.md` (CSS section) |
   | JS functions | `docs/architecture/site-structure.md` (JS section) |
   | SEO meta tags | `docs/seo/checklist.md` |
   | Bucket/DNS/cert | `docs/infrastructure/yandex-cloud.md` |
   | Deploy process | `docs/dev/deploy.md` |
   | Completed improvement | `docs/dev/improvement-plan.md` (mark ✅) |

3. **Make surgical edits** — Only update the specific section affected. Don't rewrite entire docs.

4. **Update `last-updated`** date at the top of each modified doc.

5. **Check `docs/INDEX.md`** — If a new doc was created, add it to the routing table.
