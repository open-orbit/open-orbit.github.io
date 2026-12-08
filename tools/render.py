"""Render the ORBIT documentation site as static files."""

import argparse
import json
import re
from pathlib import Path
from shutil import copytree


REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "docs"
SITE = json.loads((REPO / "site.json").read_text(encoding="utf-8"))
WEB = SITE["site"].rstrip("/")
ORBIT = SITE["canonicalSpecification"]
MAIN = ORBIT + "/blob/main"
STAGING = ORBIT + "/blob/v0.1.0"
RESEARCH = ORBIT + "/blob/v0.2.0-draft.1/research/phase-seven"
REPOS = "https://github.com/open-orbit"
EXAMPLE = STAGING + "/examples/staging-exchange/0.1.0/staging-area.json"

NAV = (
    ("Specification", "/specification/"),
    ("Tools", "/tools/"),
    ("Research", "/research/"),
)
ARROW = '<span aria-hidden="true">↗</span>'


def link(label, destination):
    return f'<a href="{destination}">{label}</a>'


def links(*items):
    return '<ul class="source-links">' + "".join(
        f"<li>{link(label, url)}</li>" for label, url in items
    ) + "</ul>"


def page(origin, title, path, summary, body):
    current = ' aria-current="page"'
    navigation = "".join(
        f'<a href="{url}"{current if path == url else ""}>{label}</a>'
        for label, url in NAV
    )
    page_title = "Open ORBIT · Construction digital twins" if path == "/" else f"{title} · Open ORBIT"
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{summary}">
  <meta name="theme-color" content="#f8fafb">
  <link rel="canonical" href="{origin}{path}">
  <link rel="stylesheet" href="/assets/site.css">
  <link rel="icon" href="/assets/orbit-mark.png" type="image/png">
  <title>{page_title}</title>
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header class="top"><div class="wrap head">
    <a class="brand" href="/" aria-label="Open ORBIT home"{current if path == "/" else ""}>
      <img src="/assets/orbit-mark.png" width="36" height="32" alt="">
      <span>Open ORBIT</span>
    </a>
    <nav aria-label="Main navigation">{navigation}<a class="github" href="{ORBIT}">GitHub {ARROW}</a></nav>
  </div></header>
  <main id="content" class="wrap">{body}</main>
  <footer><div class="wrap foot">
    <div><a class="footer-name" href="/">Open ORBIT</a><p>Open Representation of Built Information and Twins</p></div>
    <nav aria-label="Project links">
      {link("Roadmap", MAIN + "/ROADMAP.md")}
      {link("Contribute", MAIN + "/CONTRIBUTING.md")}
      {link("Licenses", MAIN + "/LICENSE.md")}
      {link("Machine-readable index", "/llms.txt")}
    </nav>
  </div></footer>
</body>
</html>
'''


def heading(title, description):
    return f'<header class="page-title"><h1>{title}</h1><p>{description}</p></header>'


def row(title, text, label, url):
    return f'''<article class="row">
  <div><h3>{title}</h3><p>{text}</p></div>
  <a class="row-link" href="{url}">{label} {ARROW}</a>
</article>'''


exchange = f'''<section class="exchange" aria-labelledby="exchange-title">
  <div class="exchange-header">
    <h2 id="exchange-title">Staging exchange</h2>
    <a href="{EXAMPLE}">Example JSON {ARROW}</a>
  </div>
  <fieldset class="exchange-control">
    <legend class="sr-only">Choose a record in the example exchange</legend>
    <input type="radio" checked name="record" id="show-model" aria-controls="pane-model"><label for="show-model">Model</label>
    <input type="radio" name="record" id="show-location" aria-controls="pane-location"><label for="show-location">Location</label>
    <input type="radio" name="record" id="show-schedule" aria-controls="pane-schedule"><label for="show-schedule">Schedule</label>
    <div class="panels">
      <figure class="exchange-pane" id="pane-model">
        <div class="diagram">
          <svg viewBox="0 0 450 190" aria-hidden="true">
            <path class="wire dashed" d="m45 115 137-80 222 44-137 80zM83 122l135-78m-86 89 135-79m-84 88 134-78m-84 88 134-78M79 95l222 44M114 75l222 44m-187-64 220 44"/>
            <path class="shape" d="m112 105 79-46 138 27-79 46z"/>
            <path class="edge" d="M112 105v12l138 28 79-46V86m-79 46v13"/>
            <circle class="target" cx="229" cy="96" r="4"/>
            <path class="pointer" d="M229 96V51h133"/>
            <text x="365" y="55">staging-a</text>
          </svg>
        </div>
        <figcaption><span>IFC staging area</span><code>staging-a</code></figcaption>
      </figure>
      <figure class="exchange-pane" id="pane-location">
        <div class="diagram">
          <svg viewBox="0 0 450 190" aria-hidden="true">
            <path class="wire dashed" d="M57 47h336M57 86h336M57 125h336M57 164h336M90 29v135m60-135v135m60-135v135m60-135v135m60-135v135m60-135v135"/>
            <path class="wire" d="M57 27v137h337m-10-5 10 5-10 5M52 37l5-10 5 10"/>
            <path class="pointer dashed" d="M57 86h153v78"/>
            <circle class="target" cx="210" cy="86" r="7"/>
            <text x="225" y="79">staging-a</text>
            <text x="402" y="169">E</text><text x="43" y="27">N</text>
          </svg>
        </div>
        <figcaption><span>Projected location <small>EPSG:32618 · metres</small></span><code>499996 E, 4500003 N</code></figcaption>
      </figure>
      <figure class="exchange-pane" id="pane-schedule">
        <div class="diagram">
          <svg viewBox="0 0 450 190" aria-hidden="true">
            <path class="wire dashed" d="M48 47h354M48 89h354M48 131h354M48 164h354M65 40v125m55-125v125m55-125v125m55-125v125m55-125v125m55-125v125m55-125v125"/>
            <rect class="shape" x="65" y="57" width="126" height="24" rx="3"/>
            <text x="76" y="73">Preparation</text>
            <rect class="shape" x="266" y="100" width="129" height="24" rx="3"/>
            <text x="277" y="116">Delivery</text>
            <path class="pointer" d="M191 69h25v43h50m-7-4 7 4-7 4"/>
            <text x="222" y="94">60 min</text>
          </svg>
        </div>
        <figcaption><span>Finish-to-start precedence</span><code>60 min elapsed lag</code></figcaption>
      </figure>
    </div>
  </fieldset>
</section>'''

home = f'''
<section class="hero" aria-labelledby="home-title">
  <div class="intro">
    <h1 id="home-title">Construction data, connected.</h1>
    <p class="lede">ORBIT is an open specification for digital twins. It keeps model objects, site coordinates and schedule activities linked when data moves between construction tools.</p>
    <div class="actions">
      <a class="button" href="/specification/">Read the specification <span aria-hidden="true">→</span></a>
      <a class="text-link" href="/tools/">Get the tools</a>
    </div>
  </div>
  {exchange}
</section>
<section class="releases" aria-label="Specification versions">
  <a href="/specification/#accepted">
    <span class="eyebrow">Accepted profile</span>
    <strong>Staging Exchange <code>0.1.0</code></strong>
    <span class="release-arrow" aria-hidden="true">→</span>
  </a>
  <a href="/specification/#draft">
    <span class="eyebrow">Draft under review</span>
    <strong>Composed Twin <code>0.2.0-draft.1</code></strong>
    <span class="release-arrow" aria-hidden="true">→</span>
  </a>
</section>
<section class="content-grid evidence" aria-labelledby="evidence-title">
  <div><h2 id="evidence-title">Evidence you can reproduce</h2>
    <p>Three documented cases cover staging, beam installation and exchange with published survey and schedule data. The report gives the source files, expected results and the limits of each case.</p>
    <p><a class="text-link" href="/research/">Open the cases and methods <span aria-hidden="true">→</span></a></p>
  </div>
  <div><h2>Implement the exchange</h2>
    <p>Start with a sample file and the validator, or use the Python and TypeScript SDKs to read ORBIT data in your own tools.</p>
    <p><a class="text-link" href="/tools/">Browse tools and examples <span aria-hidden="true">→</span></a></p>
  </div>
</section>
'''

specification = heading(
    "Specification",
    "The released profile covers a small staging exchange. The composed-twin draft proposes a wider set of modules and exchange formats.",
) + f'''
<section class="content-grid doc" id="accepted">
  <div><p class="eyebrow">Accepted profile</p><h2>Staging Exchange <span class="version">0.1.0</span></h2></div>
  <div><p>Links a model asset to a projected position and a schedule activity. It supports finish-to-start precedence within one schedule, with lag measured in elapsed time.</p>
  {links(("Profile and semantic rules", STAGING + "/specification/profiles/staging-exchange/README.md"),
          ("JSON Schema", STAGING + "/schemas/staging-exchange-0.1.0.schema.json"),
          ("Release and validation fixtures", ORBIT + "/releases/tag/v0.1.0"))}</div>
</section>
<section class="content-grid doc" id="draft">
  <div><p class="eyebrow">Draft under review</p><h2>Composed Twin <span class="version">0.2.0-draft.1</span></h2></div>
  <div><p>The draft models identity, relationships, source and revision across eight domain modules. It also proposes a JSON-LD view, a portable package, a read API and revision notifications.</p>
  {links(("Universal Core", MAIN + "/specification/core/universal-core.md"),
          ("Composition and extensions", MAIN + "/specification/composition.md"),
          ("Technical contracts", MAIN + "/specification/exchange/README.md"),
          ("Draft conformance", MAIN + "/conformance/composed-twin-0.2.0-draft.1.md"),
          ("RFC 0002 and review questions", MAIN + "/rfcs/0002-composed-twin.md"))}</div>
</section>
<section class="content-grid doc" id="discovery">
  <div><h2>Machine-readable files</h2></div><div>
  {links(("Project manifest", MAIN + "/orbit.json"),
          ("Module index", MAIN + "/specification/modules/index.json"),
          ("Tool capabilities and permissions", MAIN + "/agent/capabilities.json"))}</div>
</section>
'''

tools = heading(
    "Tools and examples",
    "Validate a snapshot, read construction source files or open a site example locally.",
) + f'''
<section class="content-grid doc">
  <div><h2>SDKs and validation</h2></div><div class="rows">
  {row("Staging validator", "Check a file against the accepted Staging Exchange 0.1.0 profile.", "Validator release", REPOS + "/orbit-validator/releases/tag/v0.1.0")}
  {row("Python SDK", "Read and inspect both versions of the exchange.", "Python wheel", REPOS + "/orbit-python/releases/tag/v0.2.0-draft.1")}
  {row("TypeScript SDK", "Read the same two formats in Node.js with an independent implementation.", "npm tarball", REPOS + "/orbit-typescript/releases/tag/v0.2.0-draft.1")}
  </div>
</section>
<section class="content-grid doc">
  <div><h2>Source files and site viewer</h2></div><div>
  <p>Read an IFC placement, a Primavera P6 XER export or a survey point. The local Cesium viewer can display the mapped layer.</p>
  {links(("IFC, P6 and GIS adapters", REPOS + "/orbit-adapters"),
          ("Cesium viewer and instructions", REPOS + "/orbit-viewer"),
          ("Example datasets and expected results", REPOS + "/orbit-examples"))}</div>
</section>
<section class="content-grid doc">
  <div><h2>Agent tools</h2></div><div>
  <p>The local prototype can find records, trace sources and propose a work window for review. The approval workflow is tested in simulation.</p>
  {links(("Tool guide and permissions", MAIN + "/agent/README.md"),
          ("Local MCP server", REPOS + "/orbit-mcp"))}</div>
</section>
'''

research = heading(
    "Research and replication",
    "Three construction cases examine which facts survive an exchange and where existing evidence falls short.",
) + f'''
<section class="content-grid doc">
  <div><h2>Construction cases</h2></div><div class="rows">
  {row("Delivery handover", "Native IFC, native files with an explicit crosswalk, and Staging Exchange each preserved all eight expected fact groups in a controlled case.", "Staging comparison", MAIN + "/research/exchange-comparison.md")}
  {row("Beam installation", "Each Python–TypeScript direction preserved all 22 expected groups in the synthetic case. Local and MCP interfaces each passed 12 scripted tasks.", "Evaluation and results", RESEARCH + "/README.md")}
  {row("Survey and schedule data", "One NOAA survey mark and two public Primavera P6 files provide checks against published inputs.", "Public-data benchmark", MAIN + "/research/external-benchmark.md")}
  </div>
</section>
<section class="content-grid doc">
  <div><h2>Manuscript and data</h2></div><div>
  <p>The counts apply to the documented cases and versions. Scripted tasks measure interface behavior. Language-model performance and use on live sites remain open research questions.</p>
  {links(("Working manuscript", RESEARCH + "/manuscript.md"),
          ("Standards and ontology comparison", RESEARCH + "/standards-comparison.md"),
          ("Expected facts, evaluation scripts and pinned versions", ORBIT + "/releases/tag/v0.2.0-draft.1"),
          ("Research gap and validation plan", MAIN + "/research/gap-review/validation-plan.md"))}</div>
</section>
<section class="content-grid doc" id="participate">
  <div><h2>Participate in replication</h2></div>
  <div><p>Run the five-domain benchmark with your tools and report what was retained, changed or could not be assessed.</p>
  <p><a class="text-link" href="{RESEARCH}/partnerships.md">Read the replication protocol {ARROW}</a></p></div>
</section>
'''

PAGES = (
    ("Home", "/", "An open specification for exchanging construction digital twin data.", home),
    ("Specification", "/specification/", "Read the accepted Staging Exchange profile and the proposed ORBIT composed-twin contract.", specification),
    ("Tools", "/tools/", "Try the ORBIT validator, SDKs, adapters and construction examples.", tools),
    ("Research", "/research/", "Reproduce the ORBIT interoperability evaluation and construction cases.", research),
)


def reading_list(origin):
    return f'''# Open ORBIT documentation

> Versioned exchanges and construction interoperability evidence.

- [Accepted Staging Exchange]({origin}/specification/#accepted)
- [Composed Twin draft]({origin}/specification/#draft)
- [Installable tools and example cases]({origin}/tools/)
- [Research evaluations and replication]({origin}/research/)
- [Canonical repository manifest]({MAIN}/orbit.json)
- [Machine-readable agent capabilities]({MAIN}/agent/capabilities.json)
'''


def rendered(origin):
    for title, path, summary, body in PAGES:
        yield Path(path.strip("/")) / "index.html", page(origin, title, path, summary, body)
    urls = "\n".join(f"  <url><loc>{origin}{path}</loc></url>" for _, path, _, _ in PAGES)
    yield Path("sitemap.xml"), f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
'''
    yield Path("robots.txt"), f"User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n"
    yield Path("llms.txt"), reading_list(origin)


def https_origin(value):
    if not re.fullmatch(r"https://[A-Za-z0-9](?:[A-Za-z0-9.-]*[A-Za-z0-9])?/?", value):
        raise argparse.ArgumentTypeError("Expected an HTTPS origin such as https://orbit.crlab.uk.")
    return value.rstrip("/")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check rendered files instead of writing them.")
    parser.add_argument("--origin", type=https_origin, default=WEB)
    parser.add_argument("--output", type=Path, help="Export the whole site to a new directory.")
    args = parser.parse_args()
    target = args.output.resolve() if args.output else ROOT
    if args.output and (target == ROOT or ROOT in target.parents):
        parser.error("Choose an output directory outside docs.")
    if not args.output and args.origin != WEB:
        parser.error("A custom origin requires a separate --output directory.")
    if args.output and not args.check:
        if target.exists():
            parser.error("Choose a new output directory.")
        copytree(ROOT, target)
    for relative_path, content in rendered(args.origin):
        destination = target / relative_path
        if args.check:
            if not destination.is_file() or destination.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Stale rendered file: {destination}")
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
