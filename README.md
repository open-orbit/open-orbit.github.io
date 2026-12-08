# Open ORBIT documentation website

Source for the [public documentation](https://open-orbit.github.io/). The
canonical [ORBIT repository](https://github.com/open-orbit/orbit) owns the
specification, conformance and research artifacts. This site provides guided
entry points to them.

```sh
python tools/render.py
python tools/render.py --check
python tools/check.py
python -m http.server 8000 --directory docs
```

GitHub Pages publishes `main:/docs`. See [site.json](site.json) for source and
page locations and [LICENSE.md](LICENSE.md) for terms.
