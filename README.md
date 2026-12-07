# vpasumarthi.github.io

Source for the personal academic/professional portfolio site of **Viswanath Pasumarthi** — computational catalysis, DFT/AIMD, scientific Python software, and high performance computing.

- **Live site:** https://vpasumarthi.github.io/
- **Built with:** [Hugo](https://gohugo.io/) + [Hugo Blox](https://hugoblox.com/) (Wowchemy), Academic CV template, Tailwind CSS v4
- **Hosting:** GitHub Pages (deployed automatically from `main`)

## Prerequisites

- **Hugo Extended 0.152.2** (matches CI)
- **Node.js 20**, **pnpm 10.14.0**, and **Go** (module declares Go 1.19 minimum) for Tailwind and Hugo modules.

## Local development

```bash
# install the Tailwind/JS toolchain
pnpm install --frozen-lockfile

# run the dev server with live reload at http://localhost:1313
hugo server
```

To reproduce the production build locally (clean unused cache + minified output into `public/`):

```bash
hugo --gc --minify
```

## Content layout

- `content/authors/admin/_index.md` — profile, bio, experience, skills, selected publications, awards, education
- `content/_index.md` — landing page / section composition
- `config/_default/` — site config (`hugo.yaml`, `params.yaml`, `menus.yaml`, `languages.yaml`, `module.yaml`)
- `static/` — uploads (e.g. `uploads/Resume.pdf`) and media assets
- `assets/css/custom.css` — site-specific style overrides
- `assets/home/` — high-resolution originals of homepage figures. `layouts/_partials/responsive-image.html` serves them, and project-page figures in page bundles, as WebP copies at several widths (480 to 2400 px); the enlarged view loads the largest. Keep originals at least 2400 px wide where a source allows.

> Career facts (bio, dates, roles, publications, awards) are kept in sync with the canonical CV in the separate `my-cv` repo (`profile.md`). Do not fabricate facts here — pull from that source. See `ROADMAP.md` for the product view and task inventory.

## Deployment

Pushing to `main` triggers `.github/workflows/deploy.yml`, which:

1. Installs the toolchain (pnpm + Hugo Extended),
2. Builds with `hugo --minify`, passing the GitHub Pages base URL at build time
   (`--baseURL "${{ steps.pages.outputs.base_url }}/"`, which overrides the placeholder
   `baseURL` in `config/_default/hugo.yaml`),
3. Uploads `public/` and deploys it to the `github-pages` environment.

The workflow can also be run manually from the **Actions** tab (`workflow_dispatch`).

`.github/workflows/import-publications.yml` is an optional helper: pushing a `publications.bib`
file opens a PR that converts BibTeX entries into `content/publication/` pages.

## License

Site content © Viswanath Pasumarthi. Theme and template code are MIT-licensed (see `LICENSE.md`).
