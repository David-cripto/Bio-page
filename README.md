# David Li — personal site

A small Django project that is exported as a static site to `docs/` and served by
GitHub Pages at <https://david-cripto.github.io/Bio-page/>.

Pages: home (`/`), publications (`/publications/`), blog (`/blog/`), the IDLM post
(`/blog/idlm/`) and a "not found" page.

## Where things live

| What | Where |
| --- | --- |
| All texts, links, papers, posts | `homepage/profile_data.py` |
| Shared layout (head, header, footer, theme switch) | `homepage/templates/homepage/base.html` |
| Pages | `home.html`, `publications.html`, `blog_index.html`, `idlm_blog.html`, `404.html` in the same folder |
| Site styles and colour tokens | `homepage/static/homepage/site.css` |
| Blog post styles and diagram palette | `homepage/static/homepage/blog.css` |
| Theme switch, copy buttons, contents highlight | `homepage/static/homepage/site.js` |
| Icons (inline SVG, used as `{% icon "name" %}`) | `homepage/icons.py` |

Static files are linked with `{% asset 'path' %}`, which appends a hash of the file,
so there are no `?v=...` strings to maintain by hand.

## Local development

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python manage.py runserver 127.0.0.1:8000
```

Then open <http://localhost:8000/>.

## Editing content

Everything on the home and publications pages comes from `homepage/profile_data.py`:

- `contacts` — the profile links; `icon` is a name from `homepage/icons.py`.
- `selected_work` — the "Highlights" cards on the home page.
- `papers` — the publication list, grouped by `year` in the order given. `badge` is
  the short venue label, `kind` is `conference`, `workshop` or `preprint`, and an
  optional `award` (for example `"Oral"`) adds a second badge.
  Links: `url` is the main paper link — the title points to it (or to `title_url`)
  and its chip is named after the host (arXiv, OpenReview, otherwise Paper).
  `proceedings_url`, `openreview_url`, `code_url` and `webpage_url` are optional
  and each adds one more chip.
- `publication_stats` — the summary chips above the list. They are written by hand,
  so update them together with `papers`.
- `posts` — the cards on the blog page and the "From the blog" block.

To add a blog post: create a template that extends `homepage/base.html`, add a view
in `homepage/views.py` and a route in `homepage/urls.py`, add an entry to `posts`,
and add the route to `PAGES` in `scripts/export_github_pages.py`.

## Themes

The site has a dark and a light theme. The button in the header switches between
them and the choice is remembered in the browser.

The theme a first-time visitor sees is set by one line in `profile_data.py`:

```python
"default_theme": "light",   # "light", "dark" or "system" (follow the visitor's OS)
```

Colours are CSS variables. Site colours are defined once per theme at the top of
`site.css` (`:root` for dark, `:root[data-theme="light"]` for light); the diagram
palette (`--viz-*`) is defined the same way at the top of `blog.css`. Change a token
there and every page follows.

The animated GIFs in the post are drawn by a script in both themes
(`name.gif` for dark, `name-light.gif` for light). To redraw them:

```bash
.venv/bin/python -m pip install pillow
.venv/bin/python scripts/generate_blog_gifs.py
```

## Publishing on GitHub Pages

```bash
.venv/bin/python scripts/export_github_pages.py
.venv/bin/python scripts/preview_github_pages.py
```

The first command renders every page into `docs/` and copies only the static files
the pages actually use. The second serves `docs/` at
<http://127.0.0.1:8018/Bio-page/> exactly as GitHub Pages will (same base path,
same "not found" page), for a last look.

Commit `docs/` together with the source changes and push to `main`. GitHub Pages is
configured to serve branch `main`, folder `/docs`.

The base path defaults to `/Bio-page`; set `GITHUB_PAGES_BASE_PATH` to export for
another address, and update `site_url` in `profile_data.py` to match.

## Running as a regular Django app

`render.yaml`, `build.sh` and `Procfile` are kept for deploying the same project as
a Django service (gunicorn + whitenoise) on Render. This is optional: the site has
no database or forms, so the static export is all it needs.
