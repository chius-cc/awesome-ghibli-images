#!/usr/bin/env python3
"""Polite CLI downloader for Studio Ghibli official still images.

Reads data/ghibli-images.json and downloads stills directly from Studio Ghibli's
official server with rate-limiting and resume support.

Official usage notice (https://www.ghibli.jp/info/013344/):
  "Please use freely within the bounds of common sense."
  ("常識の範囲でご自由にお使いください")

Examples:
  python3 scripts/download.py --list
  python3 scripts/download.py --work totoro --out ./stills
  python3 scripts/download.py --work kimitachi --include-unlisted --out ./stills
  python3 scripts/download.py --all --out ./stills --delay 0.5
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "data" / "ghibli-images.json"


def load_data() -> dict:
    if not DATA_FILE.exists():
        print(f"Error: {DATA_FILE} not found. Run scripts/sync_ghibli.py first.", file=sys.stderr)
        raise SystemExit(1)
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def download_file(url: str, dest: Path) -> None:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; awesome-ghibli-images-downloader/1.0)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        dest.write_bytes(resp.read())


def main() -> int:
    parser = argparse.ArgumentParser(description="Download Studio Ghibli official still images politely.")
    parser.add_argument("--list", action="store_true", help="List available work slugs and still counts.")
    parser.add_argument("--work", action="append", default=[], help="Work slug to download (repeatable, e.g. --work totoro --work chihiro).")
    parser.add_argument("--all", action="store_true", help="Download stills for all 26 works with released galleries.")
    parser.add_argument("--include-unlisted", action="store_true", help="Also include unlisted archived CDN stills (e.g. kimitachi015/018).")
    parser.add_argument("--out", type=Path, default=Path("downloads"), help="Output directory (default: ./downloads).")
    parser.add_argument("--delay", type=float, default=0.35, help="Delay in seconds between requests (default: 0.35).")
    parser.add_argument("--dry-run", action="store_true", help="Print planned downloads without fetching files.")
    args = parser.parse_args()

    data = load_data()
    works = [w for w in data["works"] if w["image_count"] > 0]

    if args.list:
        print(f"{'SLUG':15s} {'YEAR':6s} {'COUNT':6s} TITLE")
        for w in works:
            print(f"{w['slug']:15s} {w['year']:<6d} {w['image_count']:<6d} {w['title_en']} ({w['title_ja']} / {w['title_zh']})")
        return 0

    if not args.all and not args.work:
        parser.print_help()
        return 1

    by_slug = {w["slug"]: w for w in works}
    if args.all:
        selected = works
    else:
        selected = []
        for slug in args.work:
            if slug not in by_slug:
                print(f"Unknown or empty work slug: '{slug}'. Use --list to see valid slugs.", file=sys.stderr)
                return 1
            selected.append(by_slug[slug])

    downloaded = 0
    skipped = 0
    for w in selected:
        work_dir = args.out / f"{w['year']}_{w['slug']}"
        items = list(w["images"])
        if args.include_unlisted:
            items.extend(w.get("unlisted_archive_images", []))

        print(f"\n[{w['slug']}] {w['title_en']} ({len(items)} stills) -> {work_dir}")
        if not args.dry_run:
            work_dir.mkdir(parents=True, exist_ok=True)

        for item in items:
            dest = work_dir / f"{item['id']}.jpg"
            if dest.exists():
                skipped += 1
                continue
            if args.dry_run:
                print(f"  [dry-run] {item['url']} -> {dest}")
                downloaded += 1
                continue
            try:
                download_file(item["url"], dest)
                downloaded += 1
                print(f"  saved {dest.name}")
            except Exception as exc:
                print(f"  failed {item['url']}: {exc}", file=sys.stderr)
            if args.delay > 0:
                time.sleep(args.delay)

    print(f"\nDone: {downloaded} downloaded, {skipped} skipped (already present).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
