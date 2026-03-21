# FSASPB Documentation Index
> last-updated: 2026-03-21

## Routing Table

| Code Path / Area | Scoped Instruction | Deep Doc | What It Covers |
|---|---|---|---|
| `index.html` | [site.instructions.md](../.github/instructions/site.instructions.md) | [site-structure.md](architecture/site-structure.md) | CONFIG, CSS, HTML, JS internals |
| `.vscode/**`, `*.json`, `.github/**` | [infrastructure.instructions.md](../.github/instructions/infrastructure.instructions.md) | [yandex-cloud.md](infrastructure/yandex-cloud.md) | Buckets, DNS, cert, CDN, deploy |
| `docs/**` | [docs.instructions.md](../.github/instructions/docs.instructions.md) | *(this file)* | Documentation standards |
| SEO tags, schema, robots.txt | [site.instructions.md](../.github/instructions/site.instructions.md) | [checklist.md](seo/checklist.md) | Meta tags, JSON-LD, indexing |
| Deploy workflow | [infrastructure.instructions.md](../.github/instructions/infrastructure.instructions.md) | [deploy.md](dev/deploy.md) | yc CLI, VS Code tasks, file types |
| Improvement roadmap | — | [improvement-plan.md](dev/improvement-plan.md) | Prioritized next steps |

## Quick Links

- **Layer A** (always-on): [copilot-instructions.md](../.github/copilot-instructions.md)
- **Layer B** (scoped):
  - [site.instructions.md](../.github/instructions/site.instructions.md) → `index.html`
  - [infrastructure.instructions.md](../.github/instructions/infrastructure.instructions.md) → `.vscode/**`, `*.json`, `.github/**`
  - [docs.instructions.md](../.github/instructions/docs.instructions.md) → `docs/**`
- **Layer C** (deep docs): this folder

## File Tree

```
docs/
├─ INDEX.md                      ← You are here
├─ architecture/
│  └─ site-structure.md          ← index.html internal architecture
├─ infrastructure/
│  └─ yandex-cloud.md            ← Yandex Cloud setup & resources
├─ seo/
│  └─ checklist.md               ← SEO & discoverability
└─ dev/
   ├─ deploy.md                  ← Deployment workflow
   └─ improvement-plan.md        ← Prioritized roadmap
```
