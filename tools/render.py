"""Render the English ORBIT documentation site for GitHub Pages."""

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "docs"
WEB = "https://open-orbit.github.io"
ORBIT = "https://github.com/open-orbit/orbit"
MAIN = ORBIT + "/blob/main"
PHASE = ORBIT + "/blob/81b476b58e200a795fdbb55d36cf90ae32bcff46/research/phase-seven"


def link(label, destination):
    return f'<a href="{destination}">{label}</a>'


def panel(title, detail, url, action):
    return f'<article class="panel"><h3>{title}</h3><p>{detail}</p><a href="{url}">{action} <span aria-hidden="true">↗</span></a></article>'


NAV = [("Specification", "/specification/"), ("Tools", "/tools/"), ("Research", "/research/")]


def page(title, path, summary, body):
    current = ' aria-current="page"'
    navigation = "".join(f'<a href="{url}"{current if path == url else ""}>{label}</a>' for label, url in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{summary}">
  <meta name="theme-color" content="#0d1720">
  <link rel="canonical" href="{WEB}{path}">
  <link rel="stylesheet" href="/assets/site.css">
  <link rel="icon" href="/assets/orbit-logo.png" type="image/png">
  <title>{title} · Open ORBIT</title>
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header class="top"><div class="wrap head">
    <a class="brand" href="/" aria-label="Open ORBIT home"><img src="/assets/orbit-logo.png" alt="" width="48" height="32"><span>OPEN ORBIT</span></a>
    <nav aria-label="Main navigation">{navigation}<a class="github" href="https://github.com/open-orbit">GitHub <span aria-hidden="true">↗</span></a></nav>
  </div></header>
  <main id="content" class="wrap">{body}</main>
  <footer><div class="wrap foot"><span>Open Representation of Built Information and Twins</span><div>
    {link('Roadmap', MAIN+'/ROADMAP.md')} {link('Licenses', MAIN+'/LICENSE.md')} {link('For agents', '/llms.txt')}
  </div></div></footer>
</body>
</html>
'''


def title(name, description):
    return f'<div class="heading"><h1>{name}</h1><p>{description}</p></div>'


home = f'''
<section class="hero" aria-labelledby="home-title">
  <div class="hero-text">
    <p class="eyebrow">Open Representation of Built Information and Twins</p>
    <h1 id="home-title">A common language for built-environment digital twins.</h1>
    <p>Link model objects, places, schedules and field evidence across construction tools with a versioned exchange contract.</p>
    <div class="actions"><a class="button primary" href="/specification/">Read the specification</a><a class="button" href="/tools/">Try the tools</a></div>
  </div>
  <div class="hero-art"><img src="/assets/orbit-logo.png" alt="The official Open ORBIT ring logo" width="1536" height="1024"></div>
</section>
<section class="versions" aria-label="Specification status">
  <a href="/specification/#accepted"><span>Accepted profile</span><strong>Staging Exchange <code>0.1.0</code></strong></a>
  <a href="/specification/#draft"><span>Proposed draft</span><strong>Composed Twin <code>0.2.0-draft.1</code></strong></a>
</section>
<section class="section" aria-labelledby="evidence-title">
  <div class="section-head"><h2 id="evidence-title">Measured reference results</h2><a href="/research/">See the methods and limits <span aria-hidden="true">↗</span></a></div>
  <div class="grid metrics">
    <article><strong>8 / 8</strong><p>Fact groups preserved by each of three staging exchange paths.</p></article>
    <article><strong>22 / 22</strong><p>Fact groups preserved in each direction between Python and TypeScript in the synthetic beam case.</p></article>
    <article><strong>12 / 12</strong><p>Scripted tool tasks passed through both the local and MCP interfaces.</p></article>
  </div>
</section>
<section class="section" aria-labelledby="paths-title"><div class="section-head"><h2 id="paths-title">Choose a starting point</h2></div><div class="grid">
{panel('Build an exchange','Use a versioned profile, exact schemas and passing and failing examples.','/specification/','Explore wire contracts')}
{panel('Run a construction case','Try the SDKs, IFC and P6 adapters, and the local site viewer.','/tools/','Open the tool guide')}
{panel('Reproduce the study','Review the cases, expected facts and unchanged evidence boundary.','/research/','Open the research package')}
</div></section>
'''

specification = title("Specification", "Use the released profile for the staging exchange. Review the composed-twin draft for the broader module contract.") + f'''
<section class="doc" id="accepted"><p class="eyebrow">Accepted profile</p><h2>Staging Exchange 0.1.0</h2>
<p>The accepted profile connects a source-identified model asset, projected position and schedule activity. It defines same-source finish-to-start precedence with elapsed time.</p>
<ul class="links"><li>{link('Profile and semantic rules',MAIN+'/specification/profiles/staging-exchange/README.md')}</li><li>{link('JSON Schema',MAIN+'/schemas/staging-exchange-0.1.0.schema.json')}</li><li>{link('Release and checked fixtures',ORBIT+'/releases/tag/v0.1.0')}</li></ul></section>
<section class="doc" id="draft"><p class="eyebrow">Proposed draft</p><h2>Composed Twin 0.2.0-draft.1</h2>
<p>The Universal Core defines source scope, identity, relationships, time and revisions. The draft composes eight domain modules and includes a JSON-LD view, package, read API and revision notification.</p>
<ul class="links"><li>{link('Universal Core',MAIN+'/specification/core/universal-core.md')}</li><li>{link('Composition and extensions',MAIN+'/specification/composition.md')}</li><li>{link('Technical contracts',MAIN+'/specification/exchange/README.md')}</li><li>{link('Draft conformance',MAIN+'/conformance/composed-twin-0.2.0-draft.1.md')}</li><li>{link('RFC 0002 and open review questions',MAIN+'/rfcs/0002-composed-twin.md')}</li></ul></section>
<section class="doc" id="discovery"><h2>Machine discovery</h2><ul class="links"><li>{link('Project manifest',MAIN+'/orbit.json')}</li><li>{link('Module index',MAIN+'/specification/modules/index.json')}</li><li>{link('Agent capabilities and permissions',MAIN+'/agent/capabilities.json')}</li></ul></section>
'''

packages = "https://github.com/open-orbit"
tools = title("Tools and examples", "Validate a local snapshot, read source data, or inspect a construction case in Cesium.") + f'''
<section class="section"><h2>SDKs and validation</h2><div class="grid">
{panel('Python SDK','Read and inspect Staging Exchange 0.1.0 and composed twin 0.2.0-draft.1.',packages+'/orbit-python/releases/tag/v0.2.0-draft.1','Download Python wheel')}
{panel('TypeScript SDK','An independent Node.js implementation for the same two formats.',packages+'/orbit-typescript/releases/tag/v0.2.0-draft.1','Download npm tarball')}
{panel('Staging validator','A standalone validator for the accepted Staging Exchange profile.',packages+'/orbit-validator/releases/tag/v0.1.0','Download validator')}
</div></section>
<section class="doc"><h2>Source and site inspection</h2><p>Read an IFC placement, a Primavera P6 XER export or a horizontal GIS control. Export the mapped layer and open it in the local viewer.</p>
<ul class="links"><li>{link('IFC, P6 and GIS adapters',packages+'/orbit-adapters')}</li><li>{link('Cesium viewer and local run instructions',packages+'/orbit-viewer')}</li><li>{link('Synthetic cases and expected results',packages+'/orbit-examples')}</li></ul></section>
<section class="doc"><h2>Agent tools</h2><p>Discover records, inspect their sources, analyze constraints and request a reviewable proposal. The prototype exercises human review for simulation.</p>
<ul class="links"><li>{link('Agent guide and permissions',MAIN+'/agent/README.md')}</li><li>{link('Planner and local MCP transport',packages+'/orbit-mcp')}</li></ul></section>
'''

research = title("Research and replication", "Review what the reference exchange preserved, how the checks were run and which claims still need independent evidence.") + f'''
<section class="section"><h2>Construction cases</h2><div class="case-list">
  <article><span class="eyebrow">Controlled staging</span><h3>Delivery handover</h3><p>Three paths preserved the same eight measured groups under the staging case.</p>{link('Open the staging comparison',MAIN+'/research/exchange-comparison.md')}</article>
  <article><span class="eyebrow">Synthetic beam installation</span><h3>Scheduling and field evidence</h3><p>Each SDK direction preserved 22 fact groups. The local and MCP interfaces matched all 12 scripted task outcomes.</p>{link('Open the evaluation and exact results',PHASE+'/README.md')}</article>
  <article><span class="eyebrow">Published controls</span><h3>Survey and scheduling evidence</h3><p>A known survey mark and two XER files support narrow verification of coordinate and schedule behavior.</p>{link('Open the public-data benchmark',MAIN+'/research/external-benchmark.md')}</article>
</div></section>
<section class="doc"><h2>Working manuscript and artifacts</h2><p>The counts describe the pinned cases. The agent trials measure interface behavior through scripted clients. Model task quality and field adoption are separate research questions.</p>
<ul class="links"><li>{link('Working manuscript',PHASE+'/manuscript.md')}</li><li>{link('Standards and ontology comparison',PHASE+'/standards-comparison.md')}</li><li>{link('Result fields and implementation pins',PHASE+'/results.json')}</li><li>{link('Evidence required to close the broader research gap',MAIN+'/research/gap-review/validation-plan.md')}</li></ul></section>
<section class="doc" id="participate"><h2>Participate in replication</h2><p>Independent research and construction teams can run the five-domain benchmark and report what their tools retained, changed or could not assess.</p><p>{link('Replication protocol and contribution route',PHASE+'/partnerships.md')}</p></section>
'''


PAGES = [
    ("Home","/","Open ORBIT publishes versioned digital twin exchange contracts and reproducible construction examples.",home),
    ("Specification","/specification/","Read the accepted Staging Exchange profile and the proposed ORBIT composed-twin contract.",specification),
    ("Tools","/tools/","Try the ORBIT SDKs, adapters, viewer and local agent tools.",tools),
    ("Research","/research/","Reproduce the ORBIT interoperability evaluation and construction cases.",research),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for label, path, summary, body in PAGES:
        target = ROOT / path.strip("/") / "index.html"
        output = page(label, path, summary, body)
        if args.check:
            if target.read_text(encoding="utf-8") != output:
                raise SystemExit(f"Stale rendered page: {target}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
