# Lyso-IP QC Framework Manual

Published user manual for the [lysoip_qc_framework](https://github.com/noatgnu/lysoip_qc_framework) Django app, built with [Pelican](https://getpelican.com) and published via GitHub Pages.

Source markdown and screenshots live in `manual/`. The screenshots come from a synthetic demo dataset, generated and captured by driving the real application through a browser (Playwright) — see `scripts/generate_demo_dataset.py` and `e2e/manual-tour/` in the main `lysoip_qc_framework` repo to regenerate them.

## Updating this manual

1. Regenerate `manual/*.md` and `manual/images/*.png` in the main repo (`docs/manual/`).
2. Copy the updated files into this repo's `manual/` directory.
3. Commit and push to `main` — the GitHub Actions workflow rebuilds and redeploys automatically.

## Building locally

```
pip install "pelican[markdown]"
pelican -s pelicanconf.py
```

Output lands in `output/index.html`.
