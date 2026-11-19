# Contributing to Awesome Ghibli Images

Thank you for helping keep **Awesome Ghibli Images** accurate, fast, and useful!

## Updating Official Stills

Never edit `data/ghibli-images.json`, `data/ghibli-images.csv`, or `gallery/*.md` by hand—they are generated directly from `https://www.ghibli.jp/works/`:

1. If Studio Ghibli adds a new film to `https://www.ghibli.jp/works/`, add its multilingual metadata to `WORKS_META` in [`scripts/sync_ghibli.py`](scripts/sync_ghibli.py).
2. Run `python3 scripts/sync_ghibli.py` to regenerate `data/` and `gallery/`.
3. Update the filmography index tables in both [`README.md`](README.md) and [`README.zh.md`](README.zh.md).
4. Verify everything is in sync with `python3 scripts/sync_ghibli.py --check`.

## Adding Community Tools or Official Resources

- Prefer maintained, public, open-source projects or official Studio Ghibli sites.
- Respect Studio Ghibli's official usage statement ([`https://www.ghibli.jp/info/013344/`](https://www.ghibli.jp/info/013344/)); do not add commercial resellers or unauthorized movie downloads.
- Update both `README.md` and `README.zh.md` together.
