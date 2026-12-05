# Yandex Cloud Infrastructure
> last-updated: 2026-12-05

> Archived. Production is GitHub Pages at `https://fsaspb.ru/`. See [deploy.md](../dev/deploy.md). These notes describe the former Yandex Cloud setup and are not the current deploy procedure. Do not delete the cloud resources from this document.



## Overview

| Resource | ID / Name | Status |
|---|---|---|
| Cloud | `b1gam6e7mrqno57vd2td` | Active |
| Folder | `b1gfe727t4k71v5reu6r` (fsaspb) | Active |
| Main bucket | `www.fsaspb.ru` | Website mode |
| Redirect bucket | `fsaspb.ru` | PROTOCOL_HTTPS redirect |
| Certificate | `fpq038pv1a70q4s08j1o` | ISSUED, expires 2026-06-08 |
| DNS Zone | `dnsbuk0ritkkmk95idqg` (`fsaspb.ru.`) | Active |
| DNS Zone (typo) | `dns5qcqg3b57hkrg7234` (`fsasbp.ru.`) | Exists — likely unused |
| CDN | — | **Not configured** |

## Buckets

### `www.fsaspb.ru` (main site)
- **Website settings**: `index: index.html`, `error: error.html`
- **ACL**: `allUsers` = `PERMISSION_READ` (public read)
- **Content**:
  - `index.html` — the entire site
  - `robots.txt` — crawler directives
  - `sitemap.xml` — sitemap for search engines
  - `logos/` — partner and org logos (PNG, JPG)
  - `logos/favicon-192.png` — 192×192 favicon (30 KB)
  - `logos/favicon-32.png` — 32×32 favicon (2 KB)
  - `news/` — news section images, grouped by slug (`worldcup26/`, `chrus26/`, `vahro/`, `13-19/`)
- **Deploy command**:
  ```powershell
  & "$env:USERPROFILE\yandex-cloud\bin\yc.exe" storage s3api put-object `
    --bucket www.fsaspb.ru --key index.html --body index.html `
    --content-type 'text/html; charset=utf-8'
  ```

### `fsaspb.ru` (redirect)
- **Website settings**: redirect to `https://www.fsaspb.ru` (`PROTOCOL_HTTPS`)
- **Purpose**: Naked-domain visitors are sent to `www` subdomain

## DNS Records

| Name | Type | Value | TTL |
|---|---|---|---|
| `fsaspb.ru.` | ANAME | `fsaspb.ru.website.yandexcloud.net.` | 600 |
| `www.fsaspb.ru.` | CNAME | `www.fsaspb.ru.website.yandexcloud.net.` | 600 |
| `fsaspb.ru.` | MX | `10 emx.mail.ru.` | 21600 |
| `fsaspb.ru.` | NS | `ns1.yandexcloud.net.`, `ns2.yandexcloud.net.` | 3600 |
| `_dmarc.fsaspb.ru.` | TXT | `v=DMARC1; p=reject` | 21600 |
| `mailru._domainkey.fsaspb.ru.` | TXT | DKIM key (mail.ru) | 21600 |
| `fsaspb.ru.` | TXT | `v=spf1 redirect=_spf.mail.ru` | 21600 |

## TLS Certificate

- **Managed by**: Yandex Certificate Manager (Let's Encrypt)
- **Cert ID**: `fpq038pv1a70q4s08j1o`
- **Domains**: `www.fsaspb.ru`, `fsaspb.ru`
- **Status**: ISSUED
- **Expires**: 2026-06-08 (auto-renews)
- **Challenge type**: DNS-01

## CDN (Not Yet Configured)

### Why add CDN
- Faster static asset delivery (images, logos)
- Edge caching reduces Object Storage egress
- Custom cache headers (public, max-age)
- Gzip/Brotli compression at edge

### How to set up
1. Create CDN resource:
   ```powershell
   yc cdn resource create --cname cdn.fsaspb.ru `
     --origin-bucket-source www.fsaspb.ru `
     --cert-id fpq038pv1a70q4s08j1o
   ```
2. Add DNS CNAME: `cdn.fsaspb.ru` → CDN endpoint
3. Move image URLs from `storage.yandexcloud.net/www.fsaspb.ru/...` to `cdn.fsaspb.ru/...`
4. Set cache policy: `public, max-age=86400` for images, `max-age=300` for HTML

## Email (mail.ru)

- MX → `emx.mail.ru`
- SPF → redirect to `_spf.mail.ru`
- DKIM → `mailru._domainkey.fsaspb.ru`
- DMARC → `p=reject` (strict policy)

## Notes

- **Typo domain**: `fsasbp.ru` DNS zone exists (`dns5qcqg3b57hkrg7234`). Consider whether to keep or delete.
- **yc CLI version**: currently `0.141.0` (latest available: `0.188.0`). Consider updating: `yc components update`
- **No `error.html`**: Website settings reference `error.html` but it may not be deployed. Should create and upload.
