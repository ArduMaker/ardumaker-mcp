# Publishing to the MCP Registry

`server.json` is published to the [official MCP Registry](https://registry.modelcontextprotocol.io)
as `com.ardumaker/mcp`. Other catalogs (GitHub's MCP Registry, VS Code, aggregators) read from it.

The name starts with `com.ardumaker`, so the Registry asks for proof that the publisher controls
`ardumaker.com`. The proof is a DNS TXT record holding a public key; the matching private key
signs each publish. The workflow in `.github/workflows/publish-registry.yml` does the signing.

## One-time setup

These three steps are done once, by someone who controls the domain's DNS and this repository's
settings. They need OpenSSL 3 (on macOS, `brew install openssl@3`; the system one is LibreSSL).

### 1. Generate the key pair

```bash
openssl genpkey -algorithm Ed25519 -out key.pem
```

### 2. Publish the public key as a TXT record on the apex of the domain

Print the record:

```bash
echo "ardumaker.com. IN TXT \"v=MCPv1; k=ed25519; p=$(openssl pkey -in key.pem -pubout -outform DER | tail -c 32 | base64)\""
```

Add it as a TXT record on `ardumaker.com` itself, not on a subdomain such as `_mcp-auth`. Leave
the other TXT records (SPF, site verifications) as they are. Check that it is visible:

```bash
dig TXT ardumaker.com +short
```

### 3. Store the private key as an environment secret

Print the private key in the format the publisher expects (hex):

```bash
openssl pkey -in key.pem -noout -text | sed -n '/priv:/,/pub:/p' | sed '1d;$d' | tr -d ' :\n'
```

In this repository: **Settings → Environments → New environment**, named `mcp-registry-publish`.
Add a secret named `MCP_PRIVATE_KEY` with that value. Under **Deployment branches and tags**,
allow only `main` and tags matching `v*`.

Store it on the environment, not as a plain repository secret: whoever can run a job that reads
this key can publish as `com.ardumaker/*`.

Then delete `key.pem`, or keep it somewhere safe outside the repository. Never commit it.

## Releasing

Registry versions are immutable: a version that was published cannot be changed, only superseded.

1. Change what needs changing and bump `version` in `server.json`. Use the same version in
   `plugin.json`, `gemini-extension.json` and the three `*-plugin/plugin.json` files, and in
   `.claude-plugin/marketplace.json`.
2. Run `python3 scripts/validate.py`.
3. Commit and push to `main`.
4. Tag the commit with the same version and push the tag:

```bash
git tag v1.0.0
```

```bash
git push origin v1.0.0
```

The workflow refuses to publish if the tag and `server.json` disagree. It can also be started by
hand from the **Actions** tab, which publishes whatever version `server.json` has on `main`.

## Rotating the key

Add the new key's TXT record next to the old one, replace the `MCP_PRIVATE_KEY` secret, publish
once to confirm, then remove the old TXT record. A key stays valid for as long as its record is
published, so if a key leaks, remove its record first.

## Troubleshooting

- **Login fails:** compare the "Expected proof record" the publisher prints with what
  `dig TXT ardumaker.com +short` returns. They must be identical, and the record must be on the
  apex.
- **Publish says the version exists:** bump `version`; published versions cannot be replaced.
