# Swaine D. Napier — portfolio site

The website is the `site/` folder. It's plain HTML, CSS and a little JavaScript, with no build step needed to host it.

## Put it online for free
- **Netlify Drop:** drag the `site` folder onto https://app.netlify.com/drop
- **GitHub Pages:** push `site/` to a repo and turn on Pages
- **Vercel:** `vercel deploy site`

## Placeholders to fill in
- **Résumé:** put your PDF at `site/resume.pdf`. In `tools/build_site.py`, set `RESUME = "resume.pdf"`, then rebuild.

## Changing text or images
All project text is in `PROJECTS` in `tools/build_site.py`. Each image's source file is listed in `tools/build_images.py`.

```sh
tools/.venv/bin/python tools/build_images.py   # re-render images (≈1 min)
tools/.venv/bin/python tools/build_site.py     # rewrite the pages
```

Files copied from the USB drive (Arch 2140 extras and the Revit sheets) live in `USB originals/`, so the site builds without the drive plugged in. Every image now comes from an original file except the two green pavilion study models, which come from the InDesign PDF.
