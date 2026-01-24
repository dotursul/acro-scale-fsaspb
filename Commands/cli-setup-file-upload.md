# Yandex Cloud CLI Setup Guide

## Quick Reference

| Action | Command |
|--------|---------|
| Upload file | `yc storage s3api put-object --bucket www.fsaspb.ru --key index.html --body index.html` |
| List files | `yc storage s3api list-objects --bucket www.fsaspb.ru` |
| Check bucket | `yc storage bucket get www.fsaspb.ru` |
| Bucket stats | `yc storage bucket stats www.fsaspb.ru` |

---

## Full Setup Instructions

### Step 1: Install Yandex CLI

Open PowerShell in VS Code terminal and run:

```powershell
iex (New-Object System.Net.WebClient).DownloadString('https://storage.yandexcloud.net/yandexcloud-yc/install.ps1')
```

When prompted `Add yc installation dir to your PATH? [Y/n]` → type **Y**

**Restart the terminal after installation.**

---

### Step 2: Add PATH Permanently (Optional)

If `yc` command not found in new terminals, run:

```powershell
[Environment]::SetEnvironmentVariable("Path", $env:Path + ";$env:USERPROFILE\yandex-cloud\bin", "User")
```

---

### Step 3: Initialize and Authenticate

```powershell
yc init
```

Follow the prompts:
1. Browser will open → authorize your Yandex account
2. Paste the OAuth token when prompted
3. Select your cloud
4. Select folder `b1gfe727t4k71v5reu6r`
5. Skip Compute Cloud zone → type **n**

---

### Step 4: Verify Configuration

Check your profile settings:

```powershell
yc config list
```

Expected output:
```
token: y0_AgA...
cloud-id: <your-cloud-id>
folder-id: b1gfe727t4k71v5reu6r
```

---

### Step 5: Verify Bucket Access

```powershell
yc storage bucket get www.fsaspb.ru
```

---

### Step 6: Upload index.html

Navigate to your project folder and run:

```powershell
yc storage s3api put-object --bucket www.fsaspb.ru --key index.html --body index.html
```

Your file will be available at: `https://www.fsaspb.ru/index.html`

---

## All Commands Reference

### Upload Commands

```powershell
# Upload single file
yc storage s3api put-object --bucket www.fsaspb.ru --key index.html --body index.html

# Upload file to subfolder
yc storage s3api put-object --bucket www.fsaspb.ru --key images/logo.png --body logo.png

# Upload with content type
yc storage s3api put-object --bucket www.fsaspb.ru --key index.html --body index.html --content-type "text/html"
```

### List Commands

```powershell
# List all objects in bucket
yc storage s3api list-objects --bucket www.fsaspb.ru

# List with details
yc storage bucket stats www.fsaspb.ru
```

### Delete Commands

```powershell
# Delete single file
yc storage s3api delete-object --bucket www.fsaspb.ru --key index.html
```

### Bucket Info

```powershell
# Get bucket info
yc storage bucket get www.fsaspb.ru

# Get bucket statistics
yc storage bucket stats www.fsaspb.ru
```

---

## Troubleshooting

### "yc: command not found"

Restart terminal or run:
```powershell
$env:Path += ";$env:USERPROFILE\yandex-cloud\bin"
```

### "Access Denied"

Re-authenticate:
```powershell
yc init
```

### Check current profile

```powershell
yc config list
```

---

## Project Info

- **Bucket:** `www.fsaspb.ru`
- **Folder ID:** `b1gfe727t4k71v5reu6r`
- **Website URL:** `https://www.fsaspb.ru/index.html`

---

## Quick Deploy (Copy-Paste)

```powershell
yc storage s3api put-object --bucket www.fsaspb.ru --key index.html --body index.html
```