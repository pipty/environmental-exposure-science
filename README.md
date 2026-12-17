# Environmental Exposure Science

A research and teaching knowledge base on geospatial data, environmental exposure assessment and health, maintained by Tingting Ye. Built as a Quarto website; the first empirical case analyses Dartmouth Flood Observatory event records in Australia.

- Website (once GitHub Pages deployment is enabled): https://pipty.github.io/environmental-exposure-science/
- Data provenance and limitations: [data/README.md](data/README.md)
- Version history: [CHANGELOG.md](CHANGELOG.md)

## Build the website

Install [Quarto](https://quarto.org/docs/get-started/) (the CI uses 1.6.43), then run `quarto render` and `quarto preview`. GitHub Actions builds and deploys on pushes to `main`. In repository Settings → Pages select **GitHub Actions** as the source; a repository administrator may need to do this once.

## Reproduce the flood case

Use Python 3.12 and `pip install -r requirements.txt`, then run:

```bash
python scripts/download_floods.py
python scripts/analyse_floods.py
```

The download checks the archived source file's MD5 before saving. The analysis verifies the input again, writes the Australian event CSV and regenerates both SVG figures. If the original has been downloaded separately, pass its path as an argument to `analyse_floods.py`. Data access requires internet; no residential or individual-level data are used.

Source data are subject to their own licences. Site text and original code are CC BY 4.0; see [LICENSE](LICENSE). Third-party trademarks, data and cited works retain their own terms.
