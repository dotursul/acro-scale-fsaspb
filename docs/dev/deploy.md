# Deployment Workflow
> last-updated: 2026-12-05

Production hosting is GitHub Pages for `https://fsaspb.ru/`. The public site is the isolated `_site` directory, not the repository root. Yandex Object Storage is no longer the production target. The old bucket commands are archived in [yandex-cloud.md](../infrastructure/yandex-cloud.md) and are not used for this site.

## Prerequisites
- GitHub CLI authenticated as `dotursul` (`gh auth status`)
- Repository: `dotursul/acro-scale-fsaspb`
- Production branch: `main`
- Python 3

## Build

```powershell
python scripts/build_pages.py
```

The script reads `public-files.txt`, copies only those files into `_site`, and fails if a listed file is missing, a local link is broken, a credential pattern is present, or a page still points at Yandex Object Storage.

VS Code task: **Build GitHub Pages website**.

## Preview

```powershell
python -m http.server 4173 --directory _site
```

Open `http://127.0.0.1:4173/`.

## Deploy

A push to `main` runs `.github/workflows/pages.yml`. To deploy the current `main` again:

```powershell
gh workflow run pages.yml --ref main
gh run list --workflow pages.yml --limit 5
gh run watch
```

The workflow builds `_site` and uploads that directory as the Pages artifact. It does not publish the repository root and does not use a `CNAME` file. The custom domain `fsaspb.ru` is configured in the repository Pages settings.

## DNS

REG.RU remains the DNS host (`ns1.reg.ru`, `ns2.reg.ru`). Do not change these records from the deploy script.

| Type | Name | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | dotursul.github.io. |

Keep the existing `_github-pages-challenge-dotursul` TXT record. `37.140.192.180` must not be an A record for `fsaspb.ru`.

## Verify

```powershell
Resolve-DnsName fsaspb.ru -Type A -Server 8.8.8.8
curl.exe -IL https://fsaspb.ru/
curl.exe -IL https://www.fsaspb.ru/
curl.exe -IL http://fsaspb.ru/
gh api repos/dotursul/acro-scale-fsaspb/pages --jq "{status,cname,https_enforced,html_url}"
```

## Rollback

```powershell
git revert <commit>
git push origin main
```

Do not force-push. The following push rebuilds and redeploys Pages from `main`.
