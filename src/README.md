# CADA website — build source

This folder is the generator for the static site in the repo root. **Edit here, then rebuild** — never hand-edit the built HTML.

## Files
- `build.py`       — the generator (content, section order, page assembly, data lists)
- `add.css`        — extra CSS layered on the base styles
- `index.single.html` — source HTML for sections build.py extracts (domains, ecosystem, help)
- `site.js`        — page JavaScript
- `build_site.py`  — legacy helper some CSS is pulled from

## Expected layout to rebuild
build.py uses absolute paths. In the chat workspace the layout is:
- `pdfwork/v3/build.py`, `pdfwork/v3/add.css`, `pdfwork/v3/site.js`
- `pdfwork/index.single.html`, `pdfwork/build_site.py`
- output written to the path in build.py's `R=` variable (the built-site repo)

So before rebuilding in a fresh workspace: place these files back in that structure (or update the paths at the top of build.py and the `section()`/CSS reads), then:
```
python3 build.py        # regenerates the built site
git add -A && git commit && git push
```

CSS/JS are cache-busted with a content hash; images are not — give a changed image a new filename and repoint it.
