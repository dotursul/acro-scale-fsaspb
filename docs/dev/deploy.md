# Deployment Workflow
> last-updated: 2026-06-09

## Prerequisites
- `yc` CLI installed (`$env:USERPROFILE\yandex-cloud\bin\yc.exe`)
- Authenticated profile configured (`yc config list` to verify)
- Folder set: `b1gfe727t4k71v5reu6r`

## Deploy Commands

### index.html (main site)
**VS Code task** (preferred): `Ctrl+Shift+B` → "Deploy index.html to Yandex Cloud"

**Manual**:
```powershell
& "$env:USERPROFILE\yandex-cloud\bin\yc.exe" storage s3api put-object `
  --bucket www.fsaspb.ru --key index.html --body index.html `
  --content-type 'text/html; charset=utf-8'
```

### Static files (robots.txt, sitemap.xml, error.html)
```powershell
# robots.txt
yc storage s3api put-object --bucket www.fsaspb.ru --key robots.txt --body robots.txt --content-type 'text/plain; charset=utf-8'

# sitemap.xml
yc storage s3api put-object --bucket www.fsaspb.ru --key sitemap.xml --body sitemap.xml --content-type 'application/xml; charset=utf-8'

# error.html
yc storage s3api put-object --bucket www.fsaspb.ru --key error.html --body error.html --content-type 'text/html; charset=utf-8'
```

### Images / logos
```powershell
# PNG
yc storage s3api put-object --bucket www.fsaspb.ru --key logos/example.png --body logos/example.png --content-type 'image/png'

# JPG
yc storage s3api put-object --bucket www.fsaspb.ru --key logos/example.jpg --body logos/example.jpg --content-type 'image/jpeg'

# SVG
yc storage s3api put-object --bucket www.fsaspb.ru --key logos/example.svg --body logos/example.svg --content-type 'image/svg+xml'
```

### News images
News photos are stored under `news/<slug>/` in the bucket. Keys must match `CONFIG.news.items[].cover.src` and `gallery[].src`.

```powershell
# Example: upload one news photo
& "$env:USERPROFILE\yandex-cloud\bin\yc.exe" storage s3api put-object `
  --bucket www.fsaspb.ru `
  --key news/worldcup26/IMG_8899.PNG `
  --body news/WorldCup26/IMG_8899.PNG `
  --content-type 'image/png'

# After adding news items, always redeploy index.html too
```

Current bucket prefixes: `news/worldcup26/`, `news/chrus26/`, `news/vahro/`, `news/13-19/`.

## Content-Type Reference

| Extension | Content-Type |
|---|---|
| `.html` | `text/html; charset=utf-8` |
| `.css` | `text/css; charset=utf-8` |
| `.js` | `application/javascript; charset=utf-8` |
| `.json` | `application/json; charset=utf-8` |
| `.xml` | `application/xml; charset=utf-8` |
| `.txt` | `text/plain; charset=utf-8` |
| `.png` | `image/png` |
| `.jpg` / `.jpeg` | `image/jpeg` |
| `.svg` | `image/svg+xml` |
| `.ico` | `image/x-icon` |
| `.webp` | `image/webp` |

## Verification After Deploy

```powershell
# Check bucket contents
yc storage s3api list-objects --bucket www.fsaspb.ru

# Check specific file exists (HTTP HEAD)
Invoke-WebRequest -Method Head -Uri "https://www.fsaspb.ru/" | Select-Object StatusCode, Headers

# Full site check
Start-Process "https://www.fsaspb.ru"
```

## Rollback
No versioning configured on bucket. Rollback = re-deploy previous file version from git:
```powershell
git checkout HEAD~1 -- index.html
# then deploy
```

Consider enabling bucket versioning for safety:
```powershell
yc storage bucket update --name www.fsaspb.ru --versioning versioning-enabled
```
