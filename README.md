# ELLA portfolio site

The landing page for ELLA (Freilla Mae Espinola), built with Python.

## How it works

- `content.json` holds all the text on the page. Edit this file to change wording, services, work examples, or contact details.
- `templates/index.html` is the page layout.
- `static/` holds the stylesheet, photo, and favicon.
- `build.py` combines them into a finished website in the `dist/` folder.
- `.github/workflows/deploy.yml` tells GitHub to run `build.py` and publish the result every time you push to `main`.

## Preview on your computer

```bash
pip install -r requirements.txt
python build.py --serve
```

Then open http://localhost:8000 in your browser.

## Existing blog

If this repository already has a `blog/` folder, `build.py` copies it into the site unchanged, so `/blog` keeps working. Add other folder names to `KEEP_FOLDERS` in `build.py` if needed.
