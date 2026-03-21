---
applyTo: ".vscode/**,*.json,.github/**"
---

# Infrastructure & Tooling Instructions

## VS Code Tasks
- Deploy task is in `.vscode/tasks.json`
- Command: `yc storage s3api put-object --bucket www.fsaspb.ru --key index.html --body index.html --content-type 'text/html; charset=utf-8'`
- Always set `--content-type 'text/html; charset=utf-8'` for HTML files
- For other file types: set appropriate MIME type (e.g., `text/css`, `application/javascript`, `image/png`)

## Yandex Cloud CLI (`yc`)
- Binary: `$env:USERPROFILE\yandex-cloud\bin\yc.exe`
- Auth: local CLI profile (never commit tokens)
- Cloud ID: `b1gam6e7mrqno57vd2td`
- Folder ID: `b1gfe727t4k71v5reu6r`

## Deploying New Files to Bucket
```powershell
# Upload a file
& "$env:USERPROFILE\yandex-cloud\bin\yc.exe" storage s3api put-object `
  --bucket www.fsaspb.ru `
  --key <remote-path> `
  --body <local-path> `
  --content-type '<mime-type>'

# Common content types:
# text/html; charset=utf-8        → .html
# text/css; charset=utf-8         → .css
# application/javascript           → .js
# image/png                        → .png
# image/jpeg                       → .jpg
# image/svg+xml                    → .svg
# application/xml                  → .xml (sitemap)
# text/plain                       → .txt (robots.txt)
```

## Bucket Structure
```
www.fsaspb.ru/
├─ index.html              ← main site
├─ robots.txt              ← SEO crawl directives
├─ sitemap.xml             ← SEO sitemap
├─ error.html              ← custom error page (to be created)
└─ logos/
   ├─ fsaspb.PNG           ← federation logo (1024×1024)
   ├─ favicon-192.png      ← favicon 192×192 (30 KB)
   ├─ favicon-32.png       ← favicon 32×32 (2 KB)
   ├─ sports-committee.jpg ← partner logo
   ├─ min-sports-rf.png    ← partner logo
   └─ gymnastics-rf.png    ← partner logo
```

## Forbidden
- ❌ Never commit `yc` tokens, service account keys, or `.config/yandex-cloud/` files
- ❌ Never use `--acl public-read` without understanding implications
- ❌ Never delete the redirect bucket `fsaspb.ru`
