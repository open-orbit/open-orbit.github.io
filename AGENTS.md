# Working on the ORBIT documentation site

Open [site.json](site.json) for publication paths and sources. Edit the page
content in [tools/render.py](tools/render.py) and the layout in
[docs/assets/site.css](docs/assets/site.css). Use English and preserve the
distinction between the accepted profile and the composed draft. Link to the
canonical repository for the specification and evidence. Regenerate pages with
`python tools/render.py` and run `python tools/render.py --check` and
`python tools/check.py` before publishing. GitHub Pages publishes `main:/docs`.

For a separate server, follow [DEPLOYMENT.md](DEPLOYMENT.md). Use the
renderer to set the public origin in the export.
