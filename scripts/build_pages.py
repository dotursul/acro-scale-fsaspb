#!/usr/bin/env python3
"""Build the isolated public website in _site."""

import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "public-files.txt"
OUT = ROOT / "_site"

TEXT_EXTENSIONS = {".html", ".xml", ".txt", ".js", ".css", ".json"}
YANDEX_HOSTING = re.compile(
    r"storage\.yandexcloud\.net|yandexcloud\.net/www\.fsaspb\.ru",
    re.IGNORECASE,
)
CREDENTIAL = re.compile(
    r"(api[_-]?key|client[_-]?secret|password|private[_-]?key)\s*[:=]\s*['\"][^'\"]{6,}['\"]",
    re.IGNORECASE,
)
LOCAL_REF = re.compile(r"""(?:src|href)\s*=\s*['"]([^'"]+)['"]""", re.IGNORECASE)
ASSET_REF = re.compile(r"""['"]((?:favicon-[^'"]+|logos/[^'"]+|news/[^'"]+))['"]""")


def exact_file(base: Path, relative: str) -> bool:
    current = base
    parts = Path(relative).parts
    for part in parts:
        if not current.is_dir():
            return False
        match = next((entry for entry in current.iterdir() if entry.name == part), None)
        if match is None:
            return False
        current = match
    return current.is_file()


def manifest_paths():
    paths = []
    for raw in MANIFEST.read_text(encoding="utf-8").splitlines():
        line = raw.split("#", 1)[0].strip().replace("\\", "/")
        if line:
            paths.append(line)
    return paths


def main():
    if not MANIFEST.is_file():
        print("public-files.txt is missing")
        return 1

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()

    missing = [rel for rel in manifest_paths() if not exact_file(ROOT, rel)]
    if missing:
        print("MISSING FILES:")
        for rel in missing:
            print(f" - {rel}")
        return 1

    for rel in manifest_paths():
        destination = OUT / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / rel, destination)

    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    problems = []
    for path in OUT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(OUT).as_posix()
        if YANDEX_HOSTING.search(text):
            problems.append(f"Yandex Object Storage reference in {relative}")
        if CREDENTIAL.search(text):
            problems.append(f"Credential pattern in {relative}")
        if path.suffix.lower() != ".html":
            continue
        for ref in LOCAL_REF.findall(text):
            if ref.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            bare = ref.split("#", 1)[0].split("?", 1)[0]
            if bare in ("", "/"):
                site_relative = "index.html"
            elif bare.startswith("/"):
                site_relative = bare.lstrip("/")
            else:
                target = (path.parent / bare).resolve()
                try:
                    site_relative = target.relative_to(OUT.resolve()).as_posix()
                except ValueError:
                    problems.append(f"{relative} escapes the site: {ref}")
                    continue
            if not exact_file(OUT, site_relative):
                problems.append(f"Broken local reference {ref} in {relative}")

    index = (OUT / "index.html").read_text(encoding="utf-8")
    for rel in sorted(set(ASSET_REF.findall(index))):
        if not exact_file(OUT, rel):
            problems.append(f"Missing asset referenced by index.html: {rel}")

    if problems:
        print("VALIDATION FAILED:")
        for problem in problems:
            print(f" - {problem}")
        return 1

    print(f"Built {len(manifest_paths())} public files into {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
