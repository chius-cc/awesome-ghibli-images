<div align="right">
  English | <a href="./README.zh.md">简体中文</a>
</div>

<div align="center">

# Awesome Ghibli Images

A fast-loading, verified collection, gallery index, and developer-ready dataset of all **1,278 high-resolution still images** officially released by **Studio Ghibli**.

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License](https://img.shields.io/badge/license-CC0--1.0-blue.svg)](LICENSE)
[![Works](https://img.shields.io/badge/works-26%20galleries-green.svg)](#filmography-and-galleries)
[![Stills](https://img.shields.io/badge/stills-1%2C278%20official-orange.svg)](data/ghibli-images.json)
[![Sync Check](https://github.com/chius-me/awesome-ghibli-images/actions/workflows/sync-check.yml/badge.svg)](https://github.com/chius-me/awesome-ghibli-images/actions/workflows/sync-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Usage Policy](#usage-policy-and-notes) · [Filmography & Galleries](#filmography-and-galleries) · [Data & CLI Tools](#machine-readable-data-and-cli-tools) · [Ecosystem](#official-resources-and-community-tools) · [Contributing](#contributing)

</div>

---

## Why This Repository?

Studio Ghibli generously released high-resolution still images from 26 works for free use *"within the bounds of common sense"* ([official statement](https://www.ghibli.jp/info/013344/)). Most GitHub mirrors dump all 1,200+ full-resolution JPEGs into a single Markdown file—causing slow page loads and broken GitHub Camo thumbnails—and often drift out of sync with `ghibli.jp`.

This repository solves that cleanly:

- **Fast-loading per-film galleries**: Browse each film cleanly inside [`gallery/`](gallery/) (only 50 stills per page, or 28 for *On Your Mark*), with zero dead links.
- **Exact parity with `ghibli.jp`**: Audited directly against official HTTPS pages, including `kimitachi051.jpg` and `kimitachi052.jpg` from *The Boy and the Heron* (commonly missed by naive `001–050` scripts).
- **Machine-readable datasets**: Ready-to-use [`data/ghibli-images.json`](data/ghibli-images.json) and [`data/ghibli-images.csv`](data/ghibli-images.csv) manifests with multilingual titles, directors, years, and HTTPS URLs.
- **Zero-dependency CLI scripts**: Rate-limited downloader ([`scripts/download.py`](scripts/download.py)) and official drift checker ([`scripts/sync_ghibli.py`](scripts/sync_ghibli.py)).

## Usage Policy and Notes

- **Official statement**: [https://www.ghibli.jp/info/013344/](https://www.ghibli.jp/info/013344/) — *"常識の範囲でご自由にお使いください"* (*"Please use freely within the bounds of common sense."*).
- **Copyright boundary**: This repository's curated index, metadata, and scripts are dedicated to the public domain under [CC0 1.0 Universal](LICENSE). All still images remain copyright **© Studio Ghibli** and are hotlinked directly from `ghibli.jp`. Avoid commercial exploitation, misrepresentation, or redistribution that violates Ghibli's common-sense terms.
- **Why 26 galleries instead of 27?** Studio Ghibli's official [Works directory](https://www.ghibli.jp/works/) lists 27 titles, but *Grave of the Fireflies* (`hotarunohaka`, 1988) has **0 released stills** due to separate publishing/rights ownership.
- **Why does *The Boy and the Heron* reach `kimitachi052.jpg`?** The official page displays 50 stills numbered `001–052`, skipping `015` and `018`. Both `kimitachi051.jpg` and `kimitachi052.jpg` are included in [`gallery/kimitachi.md`](gallery/kimitachi.md), while the two unlisted CDN files (`015`, `018`) are preserved transparently in an archive note and in `data/ghibli-images.json`.

## Filmography and Galleries

Sorted newest-first to match Studio Ghibli's official catalog. Click any **Gallery** link to browse all stills for that work.

| Preview | Year | Title (EN / JA) | Director | Stills | Links |
| :---: | :---: | --- | --- | :---: | --- |
| <a href="gallery/kimitachi.md"><img src="https://www.ghibli.jp/gallery/kimitachi001.jpg" width="160" alt="The Boy and the Heron" loading="lazy"/></a> | 2023 | **The Boy and the Heron**<br/><sub>君たちはどう生きるか</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/kimitachi.md) · [Official](https://www.ghibli.jp/works/kimitachi/) |
| <a href="gallery/aya.md"><img src="https://www.ghibli.jp/gallery/aya001.jpg" width="160" alt="Earwig and the Witch" loading="lazy"/></a> | 2020 | **Earwig and the Witch**<br/><sub>アーヤと魔女</sub> | Goro Miyazaki | 50 | [Gallery](gallery/aya.md) · [Official](https://www.ghibli.jp/works/aya/) |
| <a href="gallery/red-turtle.md"><img src="https://www.ghibli.jp/gallery/redturtle001.jpg" width="160" alt="The Red Turtle" loading="lazy"/></a> | 2016 | **The Red Turtle**<br/><sub>レッドタートル ある島の物語</sub> | Michaël Dudok de Wit | 50 | [Gallery](gallery/red-turtle.md) · [Official](https://www.ghibli.jp/works/red-turtle/) |
| <a href="gallery/marnie.md"><img src="https://www.ghibli.jp/gallery/marnie001.jpg" width="160" alt="When Marnie Was There" loading="lazy"/></a> | 2014 | **When Marnie Was There**<br/><sub>思い出のマーニー</sub> | Hiromasa Yonebayashi | 50 | [Gallery](gallery/marnie.md) · [Official](https://www.ghibli.jp/works/marnie/) |
| <a href="gallery/kaguyahime.md"><img src="https://www.ghibli.jp/gallery/kaguyahime001.jpg" width="160" alt="The Tale of the Princess Kaguya" loading="lazy"/></a> | 2013 | **The Tale of the Princess Kaguya**<br/><sub>かぐや姫の物語</sub> | Isao Takahata | 50 | [Gallery](gallery/kaguyahime.md) · [Official](https://www.ghibli.jp/works/kaguyahime/) |
| <a href="gallery/kazetachinu.md"><img src="https://www.ghibli.jp/gallery/kazetachinu001.jpg" width="160" alt="The Wind Rises" loading="lazy"/></a> | 2013 | **The Wind Rises**<br/><sub>風立ちぬ</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/kazetachinu.md) · [Official](https://www.ghibli.jp/works/kazetachinu/) |
| <a href="gallery/kokurikozaka.md"><img src="https://www.ghibli.jp/gallery/kokurikozaka001.jpg" width="160" alt="From Up on Poppy Hill" loading="lazy"/></a> | 2011 | **From Up on Poppy Hill**<br/><sub>コクリコ坂から</sub> | Goro Miyazaki | 50 | [Gallery](gallery/kokurikozaka.md) · [Official](https://www.ghibli.jp/works/kokurikozaka/) |
| <a href="gallery/karigurashi.md"><img src="https://www.ghibli.jp/gallery/karigurashi001.jpg" width="160" alt="The Secret World of Arrietty" loading="lazy"/></a> | 2010 | **The Secret World of Arrietty**<br/><sub>借りぐらしのアリエッティ</sub> | Hiromasa Yonebayashi | 50 | [Gallery](gallery/karigurashi.md) · [Official](https://www.ghibli.jp/works/karigurashi/) |
| <a href="gallery/ponyo.md"><img src="https://www.ghibli.jp/gallery/ponyo001.jpg" width="160" alt="Ponyo" loading="lazy"/></a> | 2008 | **Ponyo**<br/><sub>崖の上のポニョ</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/ponyo.md) · [Official](https://www.ghibli.jp/works/ponyo/) |
| <a href="gallery/ged.md"><img src="https://www.ghibli.jp/gallery/ged001.jpg" width="160" alt="Tales from Earthsea" loading="lazy"/></a> | 2006 | **Tales from Earthsea**<br/><sub>ゲド戦記</sub> | Goro Miyazaki | 50 | [Gallery](gallery/ged.md) · [Official](https://www.ghibli.jp/works/ged/) |
| <a href="gallery/howl.md"><img src="https://www.ghibli.jp/gallery/howl001.jpg" width="160" alt="Howl's Moving Castle" loading="lazy"/></a> | 2004 | **Howl's Moving Castle**<br/><sub>ハウルの動く城</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/howl.md) · [Official](https://www.ghibli.jp/works/howl/) |
| <a href="gallery/baron.md"><img src="https://www.ghibli.jp/gallery/baron001.jpg" width="160" alt="The Cat Returns" loading="lazy"/></a> | 2002 | **The Cat Returns**<br/><sub>猫の恩返し</sub> | Hiroyuki Morita | 50 | [Gallery](gallery/baron.md) · [Official](https://www.ghibli.jp/works/baron/) |
| <a href="gallery/ghiblies.md"><img src="https://www.ghibli.jp/gallery/ghiblies001.jpg" width="160" alt="Ghiblies Episode 2" loading="lazy"/></a> | 2002 | **Ghiblies Episode 2**<br/><sub>ギブリーズ episode2</sub> | Yoshiyuki Momose | 50 | [Gallery](gallery/ghiblies.md) · [Official](https://www.ghibli.jp/works/ghiblies/) |
| <a href="gallery/chihiro.md"><img src="https://www.ghibli.jp/gallery/chihiro001.jpg" width="160" alt="Spirited Away" loading="lazy"/></a> | 2001 | **Spirited Away**<br/><sub>千と千尋の神隠し</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/chihiro.md) · [Official](https://www.ghibli.jp/works/chihiro/) |
| <a href="gallery/yamada.md"><img src="https://www.ghibli.jp/gallery/yamada001.jpg" width="160" alt="My Neighbors the Yamadas" loading="lazy"/></a> | 1999 | **My Neighbors the Yamadas**<br/><sub>ホーホケキョ となりの山田くん</sub> | Isao Takahata | 50 | [Gallery](gallery/yamada.md) · [Official](https://www.ghibli.jp/works/yamada/) |
| <a href="gallery/mononoke.md"><img src="https://www.ghibli.jp/gallery/mononoke001.jpg" width="160" alt="Princess Mononoke" loading="lazy"/></a> | 1997 | **Princess Mononoke**<br/><sub>もののけ姫</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/mononoke.md) · [Official](https://www.ghibli.jp/works/mononoke/) |
| <a href="gallery/mimi.md"><img src="https://www.ghibli.jp/gallery/mimi001.jpg" width="160" alt="Whisper of the Heart" loading="lazy"/></a> | 1995 | **Whisper of the Heart**<br/><sub>耳をすませば</sub> | Yoshifumi Kondō | 50 | [Gallery](gallery/mimi.md) · [Official](https://www.ghibli.jp/works/mimi/) |
| <a href="gallery/onyourmark.md"><img src="https://www.ghibli.jp/gallery/onyourmark001.jpg" width="160" alt="On Your Mark" loading="lazy"/></a> | 1995 | **On Your Mark**<br/><sub>On Your Mark</sub> | Hayao Miyazaki | 28 | [Gallery](gallery/onyourmark.md) · [Official](https://www.ghibli.jp/works/onyourmark/) |
| <a href="gallery/tanuki.md"><img src="https://www.ghibli.jp/gallery/tanuki001.jpg" width="160" alt="Pom Poko" loading="lazy"/></a> | 1994 | **Pom Poko**<br/><sub>平成狸合戦ぽんぽこ</sub> | Isao Takahata | 50 | [Gallery](gallery/tanuki.md) · [Official](https://www.ghibli.jp/works/tanuki/) |
| <a href="gallery/umi.md"><img src="https://www.ghibli.jp/gallery/umi001.jpg" width="160" alt="Ocean Waves" loading="lazy"/></a> | 1993 | **Ocean Waves**<br/><sub>海がきこえる</sub> | Tomomi Mochizuki | 50 | [Gallery](gallery/umi.md) · [Official](https://www.ghibli.jp/works/umi/) |
| <a href="gallery/porco.md"><img src="https://www.ghibli.jp/gallery/porco001.jpg" width="160" alt="Porco Rosso" loading="lazy"/></a> | 1992 | **Porco Rosso**<br/><sub>紅の豚</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/porco.md) · [Official](https://www.ghibli.jp/works/porco/) |
| <a href="gallery/omoide.md"><img src="https://www.ghibli.jp/gallery/omoide001.jpg" width="160" alt="Only Yesterday" loading="lazy"/></a> | 1991 | **Only Yesterday**<br/><sub>おもひでぽろぽろ</sub> | Isao Takahata | 50 | [Gallery](gallery/omoide.md) · [Official](https://www.ghibli.jp/works/omoide/) |
| <a href="gallery/majo.md"><img src="https://www.ghibli.jp/gallery/majo001.jpg" width="160" alt="Kiki's Delivery Service" loading="lazy"/></a> | 1989 | **Kiki's Delivery Service**<br/><sub>魔女の宅急便</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/majo.md) · [Official](https://www.ghibli.jp/works/majo/) |
| <a href="gallery/totoro.md"><img src="https://www.ghibli.jp/gallery/totoro001.jpg" width="160" alt="My Neighbor Totoro" loading="lazy"/></a> | 1988 | **My Neighbor Totoro**<br/><sub>となりのトトロ</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/totoro.md) · [Official](https://www.ghibli.jp/works/totoro/) |
| <a href="gallery/laputa.md"><img src="https://www.ghibli.jp/gallery/laputa001.jpg" width="160" alt="Castle in the Sky" loading="lazy"/></a> | 1986 | **Castle in the Sky**<br/><sub>天空の城ラピュタ</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/laputa.md) · [Official](https://www.ghibli.jp/works/laputa/) |
| <a href="gallery/nausicaa.md"><img src="https://www.ghibli.jp/gallery/nausicaa001.jpg" width="160" alt="Nausicaä of the Valley of the Wind" loading="lazy"/></a> | 1984 | **Nausicaä of the Valley of the Wind**<br/><sub>風の谷のナウシカ</sub> | Hayao Miyazaki | 50 | [Gallery](gallery/nausicaa.md) · [Official](https://www.ghibli.jp/works/nausicaa/) |

> **Also listed on `ghibli.jp/works/` (0 released stills):** *(1988) Grave of the Fireflies* (火垂るの墓, Dir. Isao Takahata) — [Official page](https://www.ghibli.jp/works/hotarunohaka/).

## Machine-Readable Data and CLI Tools

### Structured Datasets

- [`data/ghibli-images.json`](data/ghibli-images.json) - Complete JSON manifest containing film metadata (EN/JA/ZH titles, directors, years, official HTTPS pages) and all 1,278 official still URLs (+2 unlisted archive URLs).
- [`data/ghibli-images.csv`](data/ghibli-images.csv) - Flat CSV table ready for spreadsheets, pandas, or shell pipelines.

### CLI Downloader & Official Sync

Both scripts use Python 3 standard library only (no `pip install` required):

```bash
# List all 26 works and still counts
python3 scripts/download.py --list

# Download stills for one or more films politely (with resume & rate limiting)
python3 scripts/download.py --work totoro --work chihiro --out ./downloads

# Preview without downloading
python3 scripts/download.py --work kimitachi --include-unlisted --dry-run

# Verify local manifests & galleries against live https://www.ghibli.jp/works/
python3 scripts/sync_ghibli.py --check
```

## Official Resources and Community Tools

### Official Studio Ghibli

- [Studio Ghibli Official Website](https://www.ghibli.jp/) - Official Japanese studio site and news archive.
- [Official Stills Announcement (`info/013344`)](https://www.ghibli.jp/info/013344/) - Original 2020 announcement establishing the "within the bounds of common sense" free-use policy.
- [Studio Ghibli Works Catalog](https://www.ghibli.jp/works/) - Official index of all Studio Ghibli feature works and still galleries.
- [Ghibli Museum, Mitaka (EN)](https://www.ghibli-museum.jp/en/) - Official site of the Mitaka Forest Ghibli Museum in Tokyo.
- [Ghibli Park (EN)](https://ghibli-park.jp/en/) - Official site of Ghibli Park in Aichi Prefecture.

### Open-Source Projects Using Official Stills

- [aninibread/ghibli-search](https://github.com/aninibread/ghibli-search) - Semantic text and image search engine for Studio Ghibli movie stills powered by Cloudflare Workers, R2, and AI Search.
- [ducheharsh/ghibli-api](https://github.com/ducheharsh/ghibli-api) - Lightweight random Studio Ghibli landscape image API backed by official `ghibli.jp` stills.
- [ChrolloKyber/ghibli-wallpapers](https://github.com/ChrolloKyber/ghibli-wallpapers) - Curated wallpaper selection drawn from Studio Ghibli movie stills.

## Acknowledgements

Special thanks to [@awesomedevnotes](https://github.com/awesomedevnotes) for the original [awesome-studio-ghibli-works-images](https://github.com/awesomedevnotes/awesome-studio-ghibli-works-images) repository that inspired this modernized, verified collection.

## Related Awesome Lists

- [awesome-nichijou](https://github.com/chius-me/awesome-nichijou) - Curated resource hub for Keiichi Arawi & Kyoto Animation's *Nichijou*.
- [awesome-citytheanimation](https://github.com/chius-me/awesome-citytheanimation) - Curated resource hub for Keiichi Arawi & Kyoto Animation's *CITY THE ANIMATION*.

## Contributing

Contributions (new open-source Ghibli tools, translation refinements, or sync updates when Studio Ghibli releases new stills) are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md).

## License

This curated index, dataset metadata, and scripts are dedicated to the public domain under [CC0 1.0 Universal](LICENSE). Official still images remain copyright © Studio Ghibli, provided for free use within the bounds of common sense.

<div align="center">
  <sub>Curated with ❤️ by <a href="https://chius.cc">Chius</a></sub>
</div>
