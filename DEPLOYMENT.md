# Publish ORBIT on a separate server

The documentation is a static website. GitHub hosts the source. The server
serves the rendered directory over HTTPS. The four page URLs, asset paths and
`/llms.txt` are the same on both hosts.

## Prepare a release

Run these commands from a checkout of the commit you want to serve. Use a new
output directory for each release.

```sh
export_dir="$(mktemp -d)/orbit-site"
python3 tools/render.py --origin https://orbit.crlab.uk --output "$export_dir"
python3 tools/render.py --origin https://orbit.crlab.uk --output "$export_dir" --check
python3 tools/check.py --directory "$export_dir"
tar -C "$export_dir" -czf orbit-site.tar.gz .
```

The export contains the canonical URLs, sitemap, robots file and reading list
for the selected hostname. Copy the archive to the server and extract it into
a versioned, read-only web directory, for example
`/srv/orbit/releases/<commit>/`. Point `/srv/orbit/current` to that directory.
Keep the preceding release so you can switch the link back if needed.

## Serve over HTTPS

Use the web server already serving the machine. For Caddy, the host entry is

```caddyfile
orbit.crlab.uk {
    root * /srv/orbit/current
    encode gzip
    file_server
}
```

If the server has a public address and can receive web traffic, add a DNS-only
`A` record for `orbit` in the `crlab.uk` zone. Add an `AAAA` record only if
the server also accepts traffic over IPv6. Caddy obtains and renews the HTTPS
certificate when the hostname resolves and ports 80 and 443 are reachable.

For a private server with an existing Cloudflare Tunnel, route
`orbit.crlab.uk` to a dedicated local static web service through that tunnel.
The origin can listen on loopback when it runs on the same machine as the
connector. Use one routing method for the hostname.

[Caddy automatic HTTPS](https://caddyserver.com/docs/automatic-https) ·
[Cloudflare DNS records](https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/) ·
[Cloudflare Tunnel setup](https://developers.cloudflare.com/tunnel/get-started/)

## Check the live domain

Confirm HTTPS and a successful response at `/`, `/specification/`, `/tools/`,
`/research/`, `/llms.txt` and `/sitemap.xml`. Check that the canonical URLs
and reading-list links use the new host. After the live check, update the
public website links in the ORBIT repositories and set the canonical origin
of the GitHub Pages fallback to the production host.
