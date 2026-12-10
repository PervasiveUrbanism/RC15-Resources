# RC15 website prototype

The prototype keeps the original tutorials and catalogue as authoritative sources. It stages a homepage, mapping collection and three tutorials, copying the original illustrations at build time. Other catalogue links open GitHub.

From repository root:

    python -m pip install -r website/requirements.txt
    python website/build.py
    mkdocs serve -f website/mkdocs.yml

The branch-only workflow builds a downloadable preview artifact; it does not publish or change GitHub Pages settings. Before rollout, expand the allowlist, verify image and link rendering, and review the website on desktop and mobile.
