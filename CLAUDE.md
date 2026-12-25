# Nellie Kwang's website

A personal academic site at https://nelliekwang.github.io, built with Jekyll and the [al-folio](https://github.com/alshedivat/al-folio) v1 theme. Layouts and styles come from the `al_folio_*` gems in the `Gemfile`; files in `_layouts/`, `_includes/` and `assets/js/theme.js` here override them.

This repository is public. Never commit drafts, phone numbers, addresses or award amounts.

## Where things are

| To change                     | Edit                                                                                              |
| ----------------------------- | ------------------------------------------------------------------------------------------------- |
| Home page bio                 | `_pages/about.md`                                                                                 |
| Publications                  | `_bibliography/papers.bib` (`selected = {true}` shows one on the home page)                       |
| CV page                       | `_data/cv.yml`                                                                                    |
| CV download                   | `assets/pdf/Kwang_CV.pdf`                                                                         |
| Blog posts                    | `_posts/YYYY-MM-DD-title.md`, labeled `tutorials`, `md-phd advice` or `life`                      |
| Icons on the home page        | `_data/socials.yml`                                                                               |
| Colors, fonts, spacing        | `assets/css/main.scss`                                                                            |
| Journal tiles                 | [`tools/journal-tiles/README.md`](tools/journal-tiles/README.md)                                  |
| Site icon                     | `tools/site-icon/make_icon.py`                                                                    |
| Visitor counter (GoatCounter) | `goatcounter` in `_config.yml`                                                                    |
| Like button                   | `_includes/like_button.liquid`; on for every post unless it has `likes: false`                    |
| Comments (Giscus)             | `giscus` in `_config.yml`; add `giscus_comments: true` to a post to turn them on (tutorials only) |
| Drawings in blog posts        | [`tools/blog-illustrations/README.md`](tools/blog-illustrations/README.md)                        |

`_pages/photography.md` is switched off until there are photos. Add them to `assets/img/photography/`, with location data removed, then delete the `published: false` line.

## Build and publish

```bash
export LANG=C.UTF-8 LC_ALL=C.UTF-8
bundle install && npm ci
bundle exec jekyll serve   # preview at http://localhost:4000
npx prettier . --write     # format before committing
```

Pushing to `main` runs `.github/workflows/deploy.yml`, which builds the site and puts it on the `gh-pages` branch. GitHub Pages serves that branch.
