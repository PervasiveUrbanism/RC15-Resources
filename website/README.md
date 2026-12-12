# Atlas of Methods — website publication

The main branch is the single source of truth. GitHub Actions rebuilds and publishes the website on every push to `main`. The `gh-pages` branch contains generated output; do not edit it manually. The `website-prototype` branch is retained as an archive, not a working publication branch; avoid pushing to it.

Edit tutorial Markdown and images in their existing folders and commit/push normally. To publish a new tutorial, add its entry to the illustrated catalogue in the root README (using the existing table format). The website automatically generates chapter pages, tutorial pages and sidebar navigation from that catalogue. Drafts outside the catalogue are not published. Notebooks and downloadable project files remain linked to GitHub.

To preview locally from the repository root:

    python -m pip install -r website/requirements.txt
    python website/build.py
    mkdocs serve -f website/mkdocs.generated.yml

The generated configuration, staged files and preview output are ignored by Git. Website design is maintained separately in `website/style.css`, `website/mkdocs.yml` and `website/build.py`. If a publication fails, inspect the Actions run; the previous successful website stays online.
