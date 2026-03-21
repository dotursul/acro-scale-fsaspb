---
agent: "agent"
description: "Deploy files to Yandex Cloud Object Storage bucket"
tools: ["run_in_terminal", "read_file", "get_errors"]
---

# Deploy to Yandex Cloud

Deploy one or more files to the `www.fsaspb.ru` bucket.

## Steps

1. **Validate** — Check the file for errors before deploying.
   - For `index.html`: ensure no syntax errors, CONFIG is valid
   - For other files: verify content-type is appropriate

2. **Deploy** — Use `yc` CLI:
   ```powershell
   & "$env:USERPROFILE\yandex-cloud\bin\yc.exe" storage s3api put-object `
     --bucket www.fsaspb.ru `
     --key <OBJECT_KEY> `
     --body <LOCAL_PATH> `
     --content-type '<CONTENT_TYPE>'
   ```

3. **Content-type mapping**:
   - `.html` → `text/html; charset=utf-8`
   - `.txt` → `text/plain; charset=utf-8`
   - `.xml` → `application/xml; charset=utf-8`
   - `.png` → `image/png`
   - `.jpg` → `image/jpeg`
   - `.svg` → `image/svg+xml`
   - `.ico` → `image/x-icon`

4. **Verify** — Confirm the upload succeeded (check output for `etag`).

5. **Update docs** — If the deployed change affects documentation, update the relevant doc and its `last-updated` date.
