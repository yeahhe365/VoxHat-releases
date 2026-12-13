#!/usr/bin/env python3
"""Validate the VoxHat-releases repository text and local links."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
READMES = [
    "README.md",
    "README.en.md",
    "README.zh-Hant.md",
    "README.ja.md",
    "README.ko.md",
    "README.de.md",
    "README.es.md",
]
REQUIRED_REFERENCES = [
    "assets/app-icon.png",
    "assets/og-image.png",
    "LICENSE",
    "NOTICE.md",
    "release-notes/0.9.4.md",
    "release-notes/0.9.3.md",
    "https://voxhat.com/download/",
    "https://voxhat.com/#film",
]
STALE_STRINGS = [
    "voxhat.pages.dev",
    "voicehotkey.pages.dev",
    "voicehotkey",
    "mister.yeah.he@gmail.com",
    "releases/latest",
]
TEXT_SUFFIXES = {".md", ".xml", ".yml", ".html"}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    for name in READMES:
        path = ROOT / name
        if not path.is_file():
            fail(f"missing {name}")
        text = path.read_text(encoding="utf-8")
        for reference in REQUIRED_REFERENCES:
            if reference not in text:
                fail(f"{name} does not reference {reference}")
        targets = re.findall(r"\]\(([^)]+)\)", text)
        targets += re.findall(r'(?:src|href)="([^"]+)"', text)
        for target in targets:
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            local_target = target.split("#", 1)[0].split("?", 1)[0]
            if local_target and not (ROOT / local_target).exists():
                fail(f"{name} links to missing local file {target}")

    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name != "LICENSE":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore").lower()
        for stale in STALE_STRINGS:
            if stale in text:
                fail(f"stale string {stale!r} found in {path.relative_to(ROOT)}")

    for asset in ("assets/app-icon.png", "assets/og-image.png"):
        data = (ROOT / asset).read_bytes()
        if not data.startswith(b"\x89PNG\r\n\x1a\n"):
            fail(f"{asset} is not a PNG image")

    notice = (ROOT / "NOTICE.md").read_text(encoding="utf-8")
    if "gh-pages" not in notice:
        fail("NOTICE.md must describe gh-pages publishing")

    print("release repository validation passed")


if __name__ == "__main__":
    main()
