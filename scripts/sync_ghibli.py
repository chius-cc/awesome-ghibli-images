#!/usr/bin/env python3
"""Synchronize Studio Ghibli official still images from https://www.ghibli.jp/works/.

Generates:
  - data/ghibli-images.json
  - data/ghibli-images.csv
  - gallery/<slug>.md (one fast-loading gallery page per work with released stills)

Usage:
  python3 scripts/sync_ghibli.py           # Fetch from ghibli.jp and regenerate files
  python3 scripts/sync_ghibli.py --check   # Verify local data/galleries match ghibli.jp
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
GALLERY_DIR = ROOT / "gallery"

OFFICIAL_STATEMENT_URL = "https://www.ghibli.jp/info/013344/"
OFFICIAL_WORKS_URL = "https://www.ghibli.jp/works/"

# Curated multilingual metadata sorted newest-first matching ghibli.jp/works/
WORKS_META: list[dict[str, Any]] = [
    {
        "slug": "kimitachi",
        "year": 2023,
        "title_en": "The Boy and the Heron",
        "title_ja": "君たちはどう生きるか",
        "title_zh": "你想活出怎样的人生",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "kimitachi001",
        "unlisted_archive_ids": ["kimitachi015", "kimitachi018"],
        "note_en": "The official gallery displays 50 stills numbered 001–052, skipping 015 and 018 (which remain hosted on Ghibli's CDN as unlisted files).",
        "note_zh": "官方页面展示的 50 张剧照编号跨越 001–052，跳过了 015 与 018（这两张旧图目前仍留存在官网 CDN 上可访问）。",
    },
    {
        "slug": "aya",
        "year": 2020,
        "title_en": "Earwig and the Witch",
        "title_ja": "アーヤと魔女",
        "title_zh": "阿雅与魔女",
        "director_en": "Goro Miyazaki",
        "director_ja": "宮崎吾朗",
        "director_zh": "宫崎吾朗",
        "cover_id": "aya001",
    },
    {
        "slug": "red-turtle",
        "year": 2016,
        "title_en": "The Red Turtle",
        "title_ja": "レッドタートル ある島の物語",
        "title_zh": "红海龟",
        "director_en": "Michaël Dudok de Wit",
        "director_ja": "マイケル・デュドク・ドゥ・ヴィット",
        "director_zh": "迈克尔·度德威特",
        "cover_id": "redturtle001",
    },
    {
        "slug": "marnie",
        "year": 2014,
        "title_en": "When Marnie Was There",
        "title_ja": "思い出のマーニー",
        "title_zh": "回忆中的玛妮",
        "director_en": "Hiromasa Yonebayashi",
        "director_ja": "米林宏昌",
        "director_zh": "米林宏昌",
        "cover_id": "marnie001",
    },
    {
        "slug": "kaguyahime",
        "year": 2013,
        "title_en": "The Tale of the Princess Kaguya",
        "title_ja": "かぐや姫の物語",
        "title_zh": "辉夜姬物语",
        "director_en": "Isao Takahata",
        "director_ja": "高畑勲",
        "director_zh": "高畑勋",
        "cover_id": "kaguyahime001",
    },
    {
        "slug": "kazetachinu",
        "year": 2013,
        "title_en": "The Wind Rises",
        "title_ja": "風立ちぬ",
        "title_zh": "起风了",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "kazetachinu001",
    },
    {
        "slug": "kokurikozaka",
        "year": 2011,
        "title_en": "From Up on Poppy Hill",
        "title_ja": "コクリコ坂から",
        "title_zh": "虞美人盛开的山坡",
        "director_en": "Goro Miyazaki",
        "director_ja": "宮崎吾朗",
        "director_zh": "宫崎吾朗",
        "cover_id": "kokurikozaka001",
    },
    {
        "slug": "karigurashi",
        "year": 2010,
        "title_en": "The Secret World of Arrietty",
        "title_ja": "借りぐらしのアリエッティ",
        "title_zh": "借东西的小人阿莉埃蒂",
        "director_en": "Hiromasa Yonebayashi",
        "director_ja": "米林宏昌",
        "director_zh": "米林宏昌",
        "cover_id": "karigurashi001",
    },
    {
        "slug": "ponyo",
        "year": 2008,
        "title_en": "Ponyo",
        "title_ja": "崖の上のポニョ",
        "title_zh": "悬崖上的金鱼姬",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "ponyo001",
    },
    {
        "slug": "ged",
        "year": 2006,
        "title_en": "Tales from Earthsea",
        "title_ja": "ゲド戦記",
        "title_zh": "地海战记",
        "director_en": "Goro Miyazaki",
        "director_ja": "宮崎吾朗",
        "director_zh": "宫崎吾朗",
        "cover_id": "ged001",
    },
    {
        "slug": "howl",
        "year": 2004,
        "title_en": "Howl's Moving Castle",
        "title_ja": "ハウルの動く城",
        "title_zh": "哈尔的移动城堡",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "howl001",
    },
    {
        "slug": "baron",
        "year": 2002,
        "title_en": "The Cat Returns",
        "title_ja": "猫の恩返し",
        "title_zh": "猫的报恩",
        "director_en": "Hiroyuki Morita",
        "director_ja": "森田宏幸",
        "director_zh": "森田宏幸",
        "cover_id": "baron001",
    },
    {
        "slug": "ghiblies",
        "year": 2002,
        "title_en": "Ghiblies Episode 2",
        "title_ja": "ギブリーズ episode2",
        "title_zh": "吉卜力实验剧场：Episode 2",
        "director_en": "Yoshiyuki Momose",
        "director_ja": "百瀬義行",
        "director_zh": "百濑义行",
        "cover_id": "ghiblies001",
    },
    {
        "slug": "chihiro",
        "year": 2001,
        "title_en": "Spirited Away",
        "title_ja": "千と千尋の神隠し",
        "title_zh": "千与千寻",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "chihiro001",
    },
    {
        "slug": "yamada",
        "year": 1999,
        "title_en": "My Neighbors the Yamadas",
        "title_ja": "ホーホケキョ となりの山田くん",
        "title_zh": "我的邻居山田君",
        "director_en": "Isao Takahata",
        "director_ja": "高畑勲",
        "director_zh": "高畑勋",
        "cover_id": "yamada001",
    },
    {
        "slug": "mononoke",
        "year": 1997,
        "title_en": "Princess Mononoke",
        "title_ja": "もののけ姫",
        "title_zh": "幽灵公主",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "mononoke001",
    },
    {
        "slug": "mimi",
        "year": 1995,
        "title_en": "Whisper of the Heart",
        "title_ja": "耳をすませば",
        "title_zh": "侧耳倾听",
        "director_en": "Yoshifumi Kondō",
        "director_ja": "近藤喜文",
        "director_zh": "近藤喜文",
        "cover_id": "mimi001",
    },
    {
        "slug": "onyourmark",
        "year": 1995,
        "title_en": "On Your Mark",
        "title_ja": "On Your Mark",
        "title_zh": "On Your Mark",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "onyourmark001",
    },
    {
        "slug": "tanuki",
        "year": 1994,
        "title_en": "Pom Poko",
        "title_ja": "平成狸合戦ぽんぽこ",
        "title_zh": "百变狸猫",
        "director_en": "Isao Takahata",
        "director_ja": "高畑勲",
        "director_zh": "高畑勋",
        "cover_id": "tanuki001",
    },
    {
        "slug": "umi",
        "year": 1993,
        "title_en": "Ocean Waves",
        "title_ja": "海がきこえる",
        "title_zh": "听见涛声",
        "director_en": "Tomomi Mochizuki",
        "director_ja": "望月智充",
        "director_zh": "望月智充",
        "cover_id": "umi001",
    },
    {
        "slug": "porco",
        "year": 1992,
        "title_en": "Porco Rosso",
        "title_ja": "紅の豚",
        "title_zh": "红猪",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "porco001",
    },
    {
        "slug": "omoide",
        "year": 1991,
        "title_en": "Only Yesterday",
        "title_ja": "おもひでぽろぽろ",
        "title_zh": "岁月的童话",
        "director_en": "Isao Takahata",
        "director_ja": "高畑勲",
        "director_zh": "高畑勋",
        "cover_id": "omoide001",
    },
    {
        "slug": "majo",
        "year": 1989,
        "title_en": "Kiki's Delivery Service",
        "title_ja": "魔女の宅急便",
        "title_zh": "魔女宅急便",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "majo001",
    },
    {
        "slug": "totoro",
        "year": 1988,
        "title_en": "My Neighbor Totoro",
        "title_ja": "となりのトトロ",
        "title_zh": "龙猫",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "totoro001",
    },
    {
        "slug": "hotarunohaka",
        "year": 1988,
        "title_en": "Grave of the Fireflies",
        "title_ja": "火垂るの墓",
        "title_zh": "萤火虫之墓",
        "director_en": "Isao Takahata",
        "director_ja": "高畑勲",
        "director_zh": "高畑勋",
        "cover_id": None,
        "note_en": "Listed on ghibli.jp/works/, but no free still images have been released due to separate rights ownership.",
        "note_zh": "虽收录在吉卜力官网作品页，但因版权归属原因未公开免费剧照。",
    },
    {
        "slug": "laputa",
        "year": 1986,
        "title_en": "Castle in the Sky",
        "title_ja": "天空の城ラピュタ",
        "title_zh": "天空之城",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "laputa001",
    },
    {
        "slug": "nausicaa",
        "year": 1984,
        "title_en": "Nausicaä of the Valley of the Wind",
        "title_ja": "風の谷のナウシカ",
        "title_zh": "风之谷",
        "director_en": "Hayao Miyazaki",
        "director_ja": "宮崎駿",
        "director_zh": "宫崎骏",
        "cover_id": "nausicaa001",
    },
]


def fetch_html(url: str) -> str:
    """Fetch HTML reliably via curl with retries."""
    cmd = [
        "curl",
        "-fsSL",
        "--retry",
        "3",
        "--retry-delay",
        "1",
        "--max-time",
        "20",
        "-A",
        "Mozilla/5.0 (compatible; awesome-ghibli-images-sync/1.0)",
        url,
    ]
    return subprocess.check_output(cmd, text=True, errors="ignore")


def url_exists(url: str) -> bool:
    """Check whether an image URL returns HTTP 200."""
    cmd = [
        "curl",
        "-sIL",
        "--retry",
        "2",
        "--max-time",
        "15",
        "-A",
        "Mozilla/5.0 (compatible; awesome-ghibli-images-sync/1.0)",
        "-o",
        "/dev/null",
        "-w",
        "%{http_code}",
        url,
    ]
    code = subprocess.check_output(cmd, text=True, errors="ignore").strip()
    return code == "200"


def discover_works_slugs() -> list[str]:
    html = fetch_html(OFFICIAL_WORKS_URL)
    slugs = re.findall(r'href="https://www\.ghibli\.jp/works/([^/"]+)/"', html)
    ordered: list[str] = []
    for s in slugs:
        if s not in ordered:
            ordered.append(s)
    return ordered


def fetch_work_images(slug: str) -> list[dict[str, str]]:
    url = f"https://www.ghibli.jp/works/{slug}/"
    html = fetch_html(url)
    # Capture high-resolution gallery URLs (exclude /gallery/thumb-*.jpg)
    raw = re.findall(r"https://www\.ghibli\.jp/gallery/([a-zA-Z0-9_-]+)\.jpg", html)
    seen: set[str] = set()
    images: list[dict[str, str]] = []
    for img_id in raw:
        if img_id.startswith("thumb-") or img_id in seen:
            continue
        seen.add(img_id)
        images.append(
            {
                "id": img_id,
                "url": f"https://www.ghibli.jp/gallery/{img_id}.jpg",
            }
        )
    images.sort(key=lambda x: x["id"])
    return images


def render_image_table(images: list[dict[str, str]]) -> str:
    lines = ["<table>"]
    for i in range(0, len(images), 3):
        chunk = images[i : i + 3]
        lines.append("    <tr>")
        for item in chunk:
            img_id = item["id"]
            url = item["url"]
            lines.append(
                f'        <td align="center"><a href="{url}">'
                f'<img src="{url}" width="300" alt="{img_id}" loading="lazy"/>'
                f"<br /><sub><b>{img_id}</b></sub></a></td>"
            )
        lines.append("    </tr>")
    lines.append("</table>")
    return "\n".join(lines)


def render_gallery_md(
    work: dict[str, Any],
    prev_work: dict[str, Any] | None,
    next_work: dict[str, Any] | None,
) -> str:
    nav_parts = ["[← English Index](../README.md)", "[← 中文目录](../README.zh.md)"]
    if prev_work:
        nav_parts.append(f"[‹ {prev_work['year']} {prev_work['title_en']}](./{prev_work['slug']}.md)")
    if next_work:
        nav_parts.append(f"[{next_work['year']} {next_work['title_en']} ›](./{next_work['slug']}.md)")
    nav_bar = " · ".join(nav_parts)

    lines = [
        f"<div align=\"center\">",
        "",
        f"# ({work['year']}) {work['title_en']}",
        f"### {work['title_ja']} · {work['title_zh']}",
        "",
        nav_bar,
        "",
        "</div>",
        "",
        "---",
        "",
        f"- **Director / 导演:** {work['director_en']} ({work['director_ja']} / {work['director_zh']})",
        f"- **Official Gallery / 官方图库:** [{work['official_url']}]({work['official_url']})",
        f"- **Released Stills / 官方剧照数:** {work['image_count']}",
        f"- **Usage Policy / 使用声明:** Free for use within the bounds of common sense ([Official Statement]({OFFICIAL_STATEMENT_URL})) · 在常识范围内自由使用",
    ]

    if work.get("note_en") or work.get("note_zh"):
        lines.append("")
        lines.append(f"> **Note:** {work.get('note_en', '')}")
        if work.get("note_zh"):
            lines.append(f"> **说明：** {work['note_zh']}")

    lines.append("")
    lines.append(render_image_table(work["images"]))

    unlisted = work.get("unlisted_archive_images") or []
    if unlisted:
        lines.extend(
            [
                "",
                "<details>",
                f"<summary>Unlisted Archive Stills on Studio Ghibli CDN ({len(unlisted)}) / 官网未列出但 CDN 仍可访问的旧编号剧照</summary>",
                "",
                render_image_table(unlisted),
                "",
                "</details>",
            ]
        )

    lines.extend(["", "---", "", '<div align="center">', "", nav_bar, "", "</div>", ""])
    return "\n".join(lines)


def build_dataset() -> tuple[dict[str, Any], str, dict[str, str]]:
    discovered = discover_works_slugs()
    known = {w["slug"] for w in WORKS_META}
    unknown = [s for s in discovered if s not in known]
    if unknown:
        print(f"[WARNING] New work slugs found on ghibli.jp/works/: {unknown}", file=sys.stderr)

    works_output: list[dict[str, Any]] = []
    for meta in WORKS_META:
        slug = meta["slug"]
        official_url = f"https://www.ghibli.jp/works/{slug}/"
        images = fetch_work_images(slug)
        unlisted_items: list[dict[str, str]] = []
        for uid in meta.get("unlisted_archive_ids", []):
            u = f"https://www.ghibli.jp/gallery/{uid}.jpg"
            if all(img["id"] != uid for img in images) and url_exists(u):
                unlisted_items.append({"id": uid, "url": u})

        cover_url = (
            f"https://www.ghibli.jp/gallery/{meta['cover_id']}.jpg"
            if meta.get("cover_id")
            else None
        )

        entry: dict[str, Any] = {
            "slug": slug,
            "year": meta["year"],
            "title_en": meta["title_en"],
            "title_ja": meta["title_ja"],
            "title_zh": meta["title_zh"],
            "director_en": meta["director_en"],
            "director_ja": meta["director_ja"],
            "director_zh": meta["director_zh"],
            "official_url": official_url,
            "gallery_path": f"gallery/{slug}.md" if images else None,
            "cover_url": cover_url,
            "image_count": len(images),
            "images": images,
        }
        if unlisted_items:
            entry["unlisted_archive_images"] = unlisted_items
        if meta.get("note_en"):
            entry["note_en"] = meta["note_en"]
        if meta.get("note_zh"):
            entry["note_zh"] = meta["note_zh"]
        works_output.append(entry)

    works_with_stills = [w for w in works_output if w["image_count"] > 0]
    total_official_stills = sum(w["image_count"] for w in works_with_stills)
    total_unlisted_stills = sum(
        len(w.get("unlisted_archive_images", [])) for w in works_with_stills
    )

    dataset = {
        "source": OFFICIAL_WORKS_URL,
        "official_statement": OFFICIAL_STATEMENT_URL,
        "license_notice": "Repository metadata is CC0 1.0 Universal. Still images are copyright © Studio Ghibli and provided for free use within the bounds of common sense.",
        "total_works_listed": len(works_output),
        "total_works_with_stills": len(works_with_stills),
        "total_official_stills": total_official_stills,
        "total_unlisted_archive_stills": total_unlisted_stills,
        "works": works_output,
    }

    # Build deterministic CSV
    csv_buf = io.StringIO()
    writer = csv.writer(csv_buf, lineterminator="\n")
    writer.writerow(
        [
            "slug",
            "year",
            "title_en",
            "title_ja",
            "title_zh",
            "director_en",
            "image_id",
            "url",
            "status",
        ]
    )
    for w in works_with_stills:
        for img in w["images"]:
            writer.writerow(
                [
                    w["slug"],
                    w["year"],
                    w["title_en"],
                    w["title_ja"],
                    w["title_zh"],
                    w["director_en"],
                    img["id"],
                    img["url"],
                    "official",
                ]
            )
        for img in w.get("unlisted_archive_images", []):
            writer.writerow(
                [
                    w["slug"],
                    w["year"],
                    w["title_en"],
                    w["title_ja"],
                    w["title_zh"],
                    w["director_en"],
                    img["id"],
                    img["url"],
                    "unlisted_archive",
                ]
            )

    # Build gallery markdowns
    galleries: dict[str, str] = {}
    for idx, w in enumerate(works_with_stills):
        prev_w = works_with_stills[idx - 1] if idx > 0 else None
        next_w = works_with_stills[idx + 1] if idx + 1 < len(works_with_stills) else None
        galleries[f"{w['slug']}.md"] = render_gallery_md(w, prev_w, next_w)

    return dataset, csv_buf.getvalue(), galleries


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Studio Ghibli official still images.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check whether local data and gallery files match ghibli.jp without writing changes.",
    )
    args = parser.parse_args()

    dataset, csv_text, galleries = build_dataset()
    json_text = json.dumps(dataset, ensure_ascii=False, indent=2) + "\n"

    if args.check:
        diffs: list[str] = []
        json_path = DATA_DIR / "ghibli-images.json"
        csv_path = DATA_DIR / "ghibli-images.csv"
        if not json_path.exists() or json_path.read_text(encoding="utf-8") != json_text:
            diffs.append(str(json_path.relative_to(ROOT)))
        if not csv_path.exists() or csv_path.read_text(encoding="utf-8") != csv_text:
            diffs.append(str(csv_path.relative_to(ROOT)))
        for fname, content in galleries.items():
            p = GALLERY_DIR / fname
            if not p.exists() or p.read_text(encoding="utf-8") != content:
                diffs.append(str(p.relative_to(ROOT)))
        if diffs:
            print("Drift detected in:", ", ".join(diffs), file=sys.stderr)
            return 1
        print(
            f"OK: {dataset['total_works_with_stills']} works, "
            f"{dataset['total_official_stills']} official stills (+{dataset['total_unlisted_archive_stills']} unlisted archive) are in sync."
        )
        return 0

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    GALLERY_DIR.mkdir(parents=True, exist_ok=True)

    (DATA_DIR / "ghibli-images.json").write_text(json_text, encoding="utf-8")
    (DATA_DIR / "ghibli-images.csv").write_text(csv_text, encoding="utf-8")
    for fname, content in galleries.items():
        (GALLERY_DIR / fname).write_text(content, encoding="utf-8")

    print(
        f"Synced {dataset['total_works_with_stills']} works, "
        f"{dataset['total_official_stills']} official stills "
        f"(+{dataset['total_unlisted_archive_stills']} unlisted archive)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
