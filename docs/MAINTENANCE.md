# Maintaining this profile

This repository contains the GitHub profile README and a dependency-free portfolio website. The source applications remain in separate private repositories.

## Files

- `README.md`: profile content, with local theme-aware SVG headers.
- `assets/branding/`: original profile artwork.
- `site/`: deployable HTML, CSS, JavaScript and portfolio assets.
- `scripts/validate.py`: standard-library checks for local links, SVG safety, metadata and publication hygiene.
- `.github/workflows/validate.yml`: local content validation on pushes and pull requests.
- `.github/workflows/pages.yml`: manual GitHub Pages publication from the default branch.

## Local checks and preview

Use Python 3.11 or later, from the repository root:

```sh
python scripts/validate.py
python -m http.server 8000 --directory site
```

Open `http://localhost:8000`. No package installation, application backend or environment variables are required. Stop the server with Ctrl+C.

## Publishing

Enable GitHub Pages with **Settings > Pages > Source > GitHub Actions**. After reviewing the final content, run **Actions > Publish portfolio > Run workflow** on `main`. The intended project-site address is `https://ravenumm.github.io/Ravenumm/`. The `site/` directory is uploaded as the site root.

Only the deployment job has `pages: write` and `id-token: write`. Validation uses read-only content access. Official GitHub actions are pinned to reviewed commit SHAs. Publication is manual; there are no scheduled jobs, generated contributions or automatic commits.

## Editorial rules

Keep claims tied to implementation or owner-provided background. Do not add commercial metrics, availability promises or certifications without evidence. Private project source URLs are deliberately omitted. Before adding a case study, confirm the owner may publish its content. Keep contact details, financial records and security findings out of this repository.

The printable résumé excludes email and telephone details. Review it after any content update and regenerate the PDF before publication. The social preview is a local PNG; update it alongside the SVG branding when the professional identity changes.

No license has been selected. Do not add a license until the owner chooses one.
