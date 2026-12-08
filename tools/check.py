"""Verify the public site's local assets, pages and fragments."""

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from render import PAGES, ROOT


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.references = []
        self.pagefile = path
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if identifier := attrs.get("id"):
            if identifier in self.ids:
                raise ValueError(f"Duplicate ID on {self.pagefile}: {identifier}")
            self.ids.add(identifier)
        self.references.extend(attrs[field] for field in ("src", "href") if attrs.get(field))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, default=ROOT)
    root = parser.parse_args().directory
    pages = {url: Page(root / url.strip("/") / "index.html") for _, url, _, _ in PAGES}
    for url, document in pages.items():
        for destination in document.references:
            parsed = urlsplit(destination)
            if parsed.scheme or parsed.netloc:
                continue
            target = parsed.path or url
            if target in pages:
                if parsed.fragment and parsed.fragment not in pages[target].ids:
                    raise ValueError(f"Unknown anchor on {url}: {destination}")
            elif not target.startswith("/") or not (root / target.lstrip("/")).is_file():
                raise ValueError(f"Unknown site path on {url}: {destination}")
    print(f"Checked {len(pages)} pages for local links and fragments.")


if __name__ == "__main__":
    main()
