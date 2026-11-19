<div align="right">
  <a href="./README.md">English</a> | 简体中文
</div>

<div align="center">

# Awesome Ghibli Images

吉卜力工作室官方全作品 **1,278 张高清剧照** 的高速分片画廊、精准索引与开发者数据集（在常识范围内自由使用）。

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![License](https://img.shields.io/badge/license-CC0--1.0-blue.svg)](LICENSE)
[![Works](https://img.shields.io/badge/works-26%20部画廊-green.svg)](#作品总览与分片画廊)
[![Stills](https://img.shields.io/badge/stills-1%2C278%20张官方剧照-orange.svg)](data/ghibli-images.json)
[![Sync Check](https://github.com/chius-me/awesome-ghibli-images/actions/workflows/sync-check.yml/badge.svg)](https://github.com/chius-me/awesome-ghibli-images/actions/workflows/sync-check.yml)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[使用声明与说明](#使用声明与精准说明) · [作品画廊目录](#作品总览与分片画廊) · [数据集与下载脚本](#结构化数据与命令行工具) · [官方与开源生态](#官方站点与开源生态) · [参与贡献](#参与贡献)

</div>

---

## 为什么要做这个仓库？

吉卜力工作室大方公开了旗下 26 部作品的高清剧照，允许大家**“在常识范围内自由使用”**（[官方声明](https://www.ghibli.jp/info/013344/)）。但 GitHub 上常见搬运仓库往往把 1,200 多张全分辨率大图塞进单个 README，导致页面卡顿、GitHub Camo 代理大面积裂图，且常常存在死链与漏图。

本仓库针对这些痛点做了全面重构：

- **按作品拆分的极速画廊**：每部电影拥有独立画廊页 [`gallery/`](gallery/)（每页仅加载 50 张，*On Your Mark* 为 28 张），告别单页卡死与死链。
- **与 `ghibli.jp` 官网严格对齐**：全站统一 HTTPS，并修正了《你想活出怎样的人生》机械按 `001–050` 生成导致漏掉 `kimitachi051.jpg`、`kimitachi052.jpg` 的常见失误。
- **开箱即用的结构化数据集**：提供 [`data/ghibli-images.json`](data/ghibli-images.json) 与 [`data/ghibli-images.csv`](data/ghibli-images.csv)，含英/日/中三语片名、导演、年份与直链。
- **零依赖 Python 工具链**：附带礼貌限速、支持断点续传的批量下载器（[`scripts/download.py`](scripts/download.py)）以及官网增量巡检脚本（[`scripts/sync_ghibli.py`](scripts/sync_ghibli.py)）。

## 使用声明与精准说明

- **官方原声明**：[https://www.ghibli.jp/info/013344/](https://www.ghibli.jp/info/013344/) ——「常識の範囲でご自由にお使いください」（请在常识范围内自由使用）。
- **版权边界**：本仓库的索引文档、元数据与脚本采用 [CC0 1.0 Universal](LICENSE) 协议；所有剧照版权均归 **© Studio Ghibli** 所有并直接引用官网链接，请勿用于商业侵权或违背常识的用途。
- **为什么是 26 部而不是 27 部？** 吉卜力官网[作品总览](https://www.ghibli.jp/works/)共收录 27 部作品，但《萤火虫之墓》（`hotarunohaka`，1988）因版权归属原因**未开放免费剧照（0 张）**。
- **为什么《你想活出怎样的人生》编号到了 `kimitachi052.jpg`？** 官网页面展示的 50 张剧照编号从 `001` 到 `052`，跳过了 `015` 和 `018`。本仓库在 [`gallery/kimitachi.md`](gallery/kimitachi.md) 完整收录了官方全部 50 张（含 `051`、`052`），并将官网 CDN 仍留存的两张未列出旧图（`015`、`018`）以折叠存档区与 JSON 字段透明标注。

## 作品总览与分片画廊

按上映年份倒序排列（与吉卜力官网一致）。点击任意作品的**画廊**即可流畅浏览全部高清剧照。

| 预览 | 年份 | 片名（中 / 日 / 英） | 导演 | 张数 | 链接 |
| :---: | :---: | --- | --- | :---: | --- |
| <a href="gallery/kimitachi.md"><img src="https://www.ghibli.jp/gallery/kimitachi001.jpg" width="160" alt="你想活出怎样的人生" loading="lazy"/></a> | 2023 | **你想活出怎样的人生**<br/><sub>君たちはどう生きるか · The Boy and the Heron</sub> | 宫崎骏 | 50 | [画廊](gallery/kimitachi.md) · [官网](https://www.ghibli.jp/works/kimitachi/) |
| <a href="gallery/aya.md"><img src="https://www.ghibli.jp/gallery/aya001.jpg" width="160" alt="阿雅与魔女" loading="lazy"/></a> | 2020 | **阿雅与魔女**<br/><sub>アーヤと魔女 · Earwig and the Witch</sub> | 宫崎吾朗 | 50 | [画廊](gallery/aya.md) · [官网](https://www.ghibli.jp/works/aya/) |
| <a href="gallery/red-turtle.md"><img src="https://www.ghibli.jp/gallery/redturtle001.jpg" width="160" alt="红海龟" loading="lazy"/></a> | 2016 | **红海龟**<br/><sub>レッドタートル ある島の物語 · The Red Turtle</sub> | 迈克尔·度德威特 | 50 | [画廊](gallery/red-turtle.md) · [官网](https://www.ghibli.jp/works/red-turtle/) |
| <a href="gallery/marnie.md"><img src="https://www.ghibli.jp/gallery/marnie001.jpg" width="160" alt="回忆中的玛妮" loading="lazy"/></a> | 2014 | **回忆中的玛妮**<br/><sub>思い出のマーニー · When Marnie Was There</sub> | 米林宏昌 | 50 | [画廊](gallery/marnie.md) · [官网](https://www.ghibli.jp/works/marnie/) |
| <a href="gallery/kaguyahime.md"><img src="https://www.ghibli.jp/gallery/kaguyahime001.jpg" width="160" alt="辉夜姬物语" loading="lazy"/></a> | 2013 | **辉夜姬物语**<br/><sub>かぐや姫の物語 · The Tale of the Princess Kaguya</sub> | 高畑勋 | 50 | [画廊](gallery/kaguyahime.md) · [官网](https://www.ghibli.jp/works/kaguyahime/) |
| <a href="gallery/kazetachinu.md"><img src="https://www.ghibli.jp/gallery/kazetachinu001.jpg" width="160" alt="起风了" loading="lazy"/></a> | 2013 | **起风了**<br/><sub>風立ちぬ · The Wind Rises</sub> | 宫崎骏 | 50 | [画廊](gallery/kazetachinu.md) · [官网](https://www.ghibli.jp/works/kazetachinu/) |
| <a href="gallery/kokurikozaka.md"><img src="https://www.ghibli.jp/gallery/kokurikozaka001.jpg" width="160" alt="虞美人盛开的山坡" loading="lazy"/></a> | 2011 | **虞美人盛开的山坡**<br/><sub>コクリコ坂から · From Up on Poppy Hill</sub> | 宫崎吾朗 | 50 | [画廊](gallery/kokurikozaka.md) · [官网](https://www.ghibli.jp/works/kokurikozaka/) |
| <a href="gallery/karigurashi.md"><img src="https://www.ghibli.jp/gallery/karigurashi001.jpg" width="160" alt="借东西的小人阿莉埃蒂" loading="lazy"/></a> | 2010 | **借东西的小人阿莉埃蒂**<br/><sub>借りぐらしのアリエッティ · The Secret World of Arrietty</sub> | 米林宏昌 | 50 | [画廊](gallery/karigurashi.md) · [官网](https://www.ghibli.jp/works/karigurashi/) |
| <a href="gallery/ponyo.md"><img src="https://www.ghibli.jp/gallery/ponyo001.jpg" width="160" alt="悬崖上的金鱼姬" loading="lazy"/></a> | 2008 | **悬崖上的金鱼姬**<br/><sub>崖の上のポニョ · Ponyo</sub> | 宫崎骏 | 50 | [画廊](gallery/ponyo.md) · [官网](https://www.ghibli.jp/works/ponyo/) |
| <a href="gallery/ged.md"><img src="https://www.ghibli.jp/gallery/ged001.jpg" width="160" alt="地海战记" loading="lazy"/></a> | 2006 | **地海战记**<br/><sub>ゲド戦記 · Tales from Earthsea</sub> | 宫崎吾朗 | 50 | [画廊](gallery/ged.md) · [官网](https://www.ghibli.jp/works/ged/) |
| <a href="gallery/howl.md"><img src="https://www.ghibli.jp/gallery/howl001.jpg" width="160" alt="哈尔的移动城堡" loading="lazy"/></a> | 2004 | **哈尔的移动城堡**<br/><sub>ハウルの動く城 · Howl's Moving Castle</sub> | 宫崎骏 | 50 | [画廊](gallery/howl.md) · [官网](https://www.ghibli.jp/works/howl/) |
| <a href="gallery/baron.md"><img src="https://www.ghibli.jp/gallery/baron001.jpg" width="160" alt="猫的报恩" loading="lazy"/></a> | 2002 | **猫的报恩**<br/><sub>猫の恩返し · The Cat Returns</sub> | 森田宏幸 | 50 | [画廊](gallery/baron.md) · [官网](https://www.ghibli.jp/works/baron/) |
| <a href="gallery/ghiblies.md"><img src="https://www.ghibli.jp/gallery/ghiblies001.jpg" width="160" alt="吉卜力实验剧场：Episode 2" loading="lazy"/></a> | 2002 | **吉卜力实验剧场：Episode 2**<br/><sub>ギブリーズ episode2 · Ghiblies Episode 2</sub> | 百濑义行 | 50 | [画廊](gallery/ghiblies.md) · [官网](https://www.ghibli.jp/works/ghiblies/) |
| <a href="gallery/chihiro.md"><img src="https://www.ghibli.jp/gallery/chihiro001.jpg" width="160" alt="千与千寻" loading="lazy"/></a> | 2001 | **千与千寻**<br/><sub>千と千尋の神隠し · Spirited Away</sub> | 宫崎骏 | 50 | [画廊](gallery/chihiro.md) · [官网](https://www.ghibli.jp/works/chihiro/) |
| <a href="gallery/yamada.md"><img src="https://www.ghibli.jp/gallery/yamada001.jpg" width="160" alt="我的邻居山田君" loading="lazy"/></a> | 1999 | **我的邻居山田君**<br/><sub>ホーホケキョ となりの山田くん · My Neighbors the Yamadas</sub> | 高畑勋 | 50 | [画廊](gallery/yamada.md) · [官网](https://www.ghibli.jp/works/yamada/) |
| <a href="gallery/mononoke.md"><img src="https://www.ghibli.jp/gallery/mononoke001.jpg" width="160" alt="幽灵公主" loading="lazy"/></a> | 1997 | **幽灵公主**<br/><sub>もののけ姫 · Princess Mononoke</sub> | 宫崎骏 | 50 | [画廊](gallery/mononoke.md) · [官网](https://www.ghibli.jp/works/mononoke/) |
| <a href="gallery/mimi.md"><img src="https://www.ghibli.jp/gallery/mimi001.jpg" width="160" alt="侧耳倾听" loading="lazy"/></a> | 1995 | **侧耳倾听**<br/><sub>耳をすませば · Whisper of the Heart</sub> | 近藤喜文 | 50 | [画廊](gallery/mimi.md) · [官网](https://www.ghibli.jp/works/mimi/) |
| <a href="gallery/onyourmark.md"><img src="https://www.ghibli.jp/gallery/onyourmark001.jpg" width="160" alt="On Your Mark" loading="lazy"/></a> | 1995 | **On Your Mark**<br/><sub>On Your Mark</sub> | 宫崎骏 | 28 | [画廊](gallery/onyourmark.md) · [官网](https://www.ghibli.jp/works/onyourmark/) |
| <a href="gallery/tanuki.md"><img src="https://www.ghibli.jp/gallery/tanuki001.jpg" width="160" alt="百变狸猫" loading="lazy"/></a> | 1994 | **百变狸猫**<br/><sub>平成狸合戦ぽんぽこ · Pom Poko</sub> | 高畑勋 | 50 | [画廊](gallery/tanuki.md) · [官网](https://www.ghibli.jp/works/tanuki/) |
| <a href="gallery/umi.md"><img src="https://www.ghibli.jp/gallery/umi001.jpg" width="160" alt="听见涛声" loading="lazy"/></a> | 1993 | **听见涛声**<br/><sub>海がきこえる · Ocean Waves</sub> | 望月智充 | 50 | [画廊](gallery/umi.md) · [官网](https://www.ghibli.jp/works/umi/) |
| <a href="gallery/porco.md"><img src="https://www.ghibli.jp/gallery/porco001.jpg" width="160" alt="红猪" loading="lazy"/></a> | 1992 | **红猪**<br/><sub>紅の豚 · Porco Rosso</sub> | 宫崎骏 | 50 | [画廊](gallery/porco.md) · [官网](https://www.ghibli.jp/works/porco/) |
| <a href="gallery/omoide.md"><img src="https://www.ghibli.jp/gallery/omoide001.jpg" width="160" alt="岁月的童话" loading="lazy"/></a> | 1991 | **岁月的童话**<br/><sub>おもひでぽろぽろ · Only Yesterday</sub> | 高畑勋 | 50 | [画廊](gallery/omoide.md) · [官网](https://www.ghibli.jp/works/omoide/) |
| <a href="gallery/majo.md"><img src="https://www.ghibli.jp/gallery/majo001.jpg" width="160" alt="魔女宅急便" loading="lazy"/></a> | 1989 | **魔女宅急便**<br/><sub>魔女の宅急便 · Kiki's Delivery Service</sub> | 宫崎骏 | 50 | [画廊](gallery/majo.md) · [官网](https://www.ghibli.jp/works/majo/) |
| <a href="gallery/totoro.md"><img src="https://www.ghibli.jp/gallery/totoro001.jpg" width="160" alt="龙猫" loading="lazy"/></a> | 1988 | **龙猫**<br/><sub>となりのトトロ · My Neighbor Totoro</sub> | 宫崎骏 | 50 | [画廊](gallery/totoro.md) · [官网](https://www.ghibli.jp/works/totoro/) |
| <a href="gallery/laputa.md"><img src="https://www.ghibli.jp/gallery/laputa001.jpg" width="160" alt="天空之城" loading="lazy"/></a> | 1986 | **天空之城**<br/><sub>天空の城ラピュタ · Castle in the Sky</sub> | 宫崎骏 | 50 | [画廊](gallery/laputa.md) · [官网](https://www.ghibli.jp/works/laputa/) |
| <a href="gallery/nausicaa.md"><img src="https://www.ghibli.jp/gallery/nausicaa001.jpg" width="160" alt="风之谷" loading="lazy"/></a> | 1984 | **风之谷**<br/><sub>風の谷のナウシカ · Nausicaä of the Valley of the Wind</sub> | 宫崎骏 | 50 | [画廊](gallery/nausicaa.md) · [官网](https://www.ghibli.jp/works/nausicaa/) |

> **官网作品页另有 1 部未开放剧照（0 张）：** *（1988）萤火虫之墓*（火垂るの墓，导演：高畑勋）—— [官方页面](https://www.ghibli.jp/works/hotarunohaka/)。

## 结构化数据与命令行工具

### 机器可读数据集

- [`data/ghibli-images.json`](data/ghibli-images.json) - 完整 JSON 清单，收录全部作品元数据（中/日/英片名、导演、年份、官网链接）以及 1,278 张官方剧照直链（另附 2 张未列出存档图）。
- [`data/ghibli-images.csv`](data/ghibli-images.csv) - 扁平化 CSV 表格，适合电子表格、pandas 或 Shell 脚本直接处理。

### 命令行下载与同步校验

两个脚本均只使用 Python 3 标准库（无需安装第三方依赖）：

```bash
# 列出全部 26 部作品代号（slug）与张数
python3 scripts/download.py --list

# 礼貌限速下载指定作品剧照（自动跳过已下载文件）
python3 scripts/download.py --work totoro --work chihiro --out ./downloads

# 试运行预览（不实际下载）
python3 scripts/download.py --work kimitachi --include-unlisted --dry-run

# 与 https://www.ghibli.jp/works/ 实时比对，检测官网是否上新剧照
python3 scripts/sync_ghibli.py --check
```

## 官方站点与开源生态

### 吉卜力官方站点

- [吉卜力工作室官网](https://www.ghibli.jp/) - 官方日文主站与公告存档。
- [官方免费剧照开放声明（`info/013344`）](https://www.ghibli.jp/info/013344/) - 2020 年发布剧照时的原始使用规则说明。
- [吉卜力官方作品总览](https://www.ghibli.jp/works/) - 全系列电影官方页面与原始剧照入口。
- [三鹰之森吉卜力美术馆](https://www.ghibli-museum.jp/en/) - 东京三鹰市官方美术馆网站。
- [吉卜力公园（Ghibli Park）](https://ghibli-park.jp/en/) - 爱知县吉卜力主题公园官网。

### 基于官方剧照的开源项目

- [aninibread/ghibli-search](https://github.com/aninibread/ghibli-search) - 基于 Cloudflare Workers / R2 / AI Search 构建的吉卜力剧照语义与以图搜图引擎。
- [ducheharsh/ghibli-api](https://github.com/ducheharsh/ghibli-api) - 基于官网剧照的轻量级随机风景剧照 API。
- [ChrolloKyber/ghibli-wallpapers](https://github.com/ChrolloKyber/ghibli-wallpapers) - 精选适合桌面壁纸使用的吉卜力电影剧照合集。

## 鸣谢

特别感谢 [@awesomedevnotes](https://github.com/awesomedevnotes) 创建的 [awesome-studio-ghibli-works-images](https://github.com/awesomedevnotes/awesome-studio-ghibli-works-images) 仓库，为这份升级重构版提供了最初的灵感。

## 相关 Awesome 列表

- [awesome-nichijou](https://github.com/chius-me/awesome-nichijou) - 新井圭一 × 京都动画《日常》精选资源列表。
- [awesome-citytheanimation](https://github.com/chius-me/awesome-citytheanimation) - 新井圭一 × 京都动画《CITY THE ANIMATION》精选资源列表。

## 参与贡献

欢迎提交 PR（补充优质吉卜力开源工具、完善译名，或在吉卜力官网发布新作品剧照后运行 `python3 scripts/sync_ghibli.py` 同步更新）！提交前请阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 协议

本仓库的索引文档、元数据与脚本采用 [CC0 1.0 Universal](LICENSE) 协议发布至公共领域。全部官方剧照版权归 © Studio Ghibli 所有，请遵循官网“在常识范围内自由使用”原则。

<div align="center">
  <sub>Curated with ❤️ by <a href="https://chius.cc">Chius</a></sub>
</div>
