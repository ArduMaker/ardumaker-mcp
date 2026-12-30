# ArduMaker MCP

Run your infrastructure and your projects from an AI agent. This repository packages
[ArduMaker](https://ardumaker.com)'s remote MCP server as a plugin for the main AI coding and chat
clients, together with skills that teach the agent how to use it well.

With it, an agent can create and operate VPS with root, deploy a GitHub repository to a domain
with SSL, install apps (PostgreSQL, MySQL, Redis, n8n, Docker, WordPress), manage DNS and email,
and plan work in projects, stages and tasks, always on behalf of the person who signed in and
within the scope that person granted.

- **Server:** `https://mcp.ardumaker.com/mcp` (Streamable HTTP, OAuth 2.1 sign-in)
- **Tools:** 334, listed in [docs/tools.md](docs/tools.md) and live at
  <https://mcp.ardumaker.com/tools.json>
- **Docs:** <https://ardumaker.com/mcp/docs/>

You need an ArduMaker account. The first time a client connects, your browser opens so you can
approve the connection and choose what the agent may reach (all projects or some, all VPS or some,
read-only or not). You can review and revoke connections from your ArduMaker account at any time.

## Install

### Claude Code

```bash
claude plugin marketplace add ArduMaker/ardumaker-mcp
```

```bash
claude plugin install ardumaker@ardumaker
```

Inside a session the same two steps are `/plugin marketplace add ArduMaker/ardumaker-mcp` and
`/plugin install ardumaker@ardumaker`. The plugin adds the server and the skills.

Only the server, without the skills:

```bash
claude mcp add --transport http ardumaker https://mcp.ardumaker.com/mcp
```

### Claude (web, desktop and mobile)

Open **Settings → Connectors → Add custom connector** and enter
`https://mcp.ardumaker.com/mcp`, or use this link, which prefills the form:

<https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=ArduMaker&connectorUrl=https%3A%2F%2Fmcp.ardumaker.com%2Fmcp>

On Team and Enterprise plans an organization owner adds the connector once; each member then
signs in with their own ArduMaker account.

### Codex

```bash
codex plugin marketplace add ArduMaker/ardumaker-mcp
```

```bash
codex plugin add ardumaker@ardumaker
```

Only the server:

```bash
codex mcp add ardumaker --url https://mcp.ardumaker.com/mcp
```

```bash
codex mcp login ardumaker
```

### Gemini CLI

```bash
gemini extensions install https://github.com/ArduMaker/ardumaker-mcp
```

### Cursor

Add the server to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project):

```json
{
  "mcpServers": {
    "ardumaker": {
      "url": "https://mcp.ardumaker.com/mcp"
    }
  }
}
```

### VS Code

```bash
code --add-mcp '{"name":"ardumaker","type":"http","url":"https://mcp.ardumaker.com/mcp"}'
```

### Any other MCP client

Point it at `https://mcp.ardumaker.com/mcp`. A client identifies itself with a Client ID
Metadata Document or with dynamic client registration, so no client id or API key has to be
configured by hand.

### Without a browser (CI, scripts, the API)

Create a personal API key in your ArduMaker account and send it as the bearer token. There is no
sign-in step: the key carries the scope you gave it.

```bash
claude mcp add --transport http ardumaker https://mcp.ardumaker.com/mcp/core --header "Authorization: Bearer $ARDUMAKER_API_KEY"
```

Any client that lets you set a header works the same way: point it at the endpoint and add
`Authorization: Bearer amk_...`.

Give the key only what the job needs. A key can be read-only, limited to some companies, projects
or VPS, limited to some sections of the account, and restricted to a list of IP addresses. A key
can never be used to create, list or revoke API keys.

### Only the skills

The skills follow the open Agent Skills format and work in any agent that supports it:

```bash
npx skills add ArduMaker/ardumaker-mcp
```

## Smaller endpoints

The full server has many tools. If your client limits how many it can load, or you only need one
area, connect to a narrower endpoint instead. The sign-in is the same. `/mcp/core` is the one to
start with.

Every endpoint has `search_tools`, which finds a tool by what it does across the whole catalogue
and says which endpoints serve it.

| Endpoint | What it serves |
|---|---|
| `https://mcp.ardumaker.com/mcp` | Everything |
| `https://mcp.ardumaker.com/mcp/core` | The essentials in about forty tools: servers, apps, domains, deploys, logs, projects and tasks. Nothing here buys a server or runs free-form shell or SQL |
| `https://mcp.ardumaker.com/mcp/vps` | VPS, apps, domains and nginx, databases, deploys, tunnels, logs |
| `https://mcp.ardumaker.com/mcp/projects` | Projects, stages, tasks, checklists, calendar, meetings |
| `https://mcp.ardumaker.com/mcp/infra` | Email, domains and DNS, blogs, API keys, WhatsApp sandbox |
| `https://mcp.ardumaker.com/mcp/wordpress` | WordPress sites |

## Skills

| Skill | Use it for |
|---|---|
| [ardumaker-getting-started](skills/ardumaker-getting-started/SKILL.md) | The rules of the server: session context, pagination, errors, retries, untrusted content |
| [ardumaker-deploy-app](skills/ardumaker-deploy-app/SKILL.md) | Publishing a repo on a domain, installing apps, creating a VPS |
| [ardumaker-vps-operations](skills/ardumaker-vps-operations/SKILL.md) | Status, logs, services, files, shell commands, tunnels |
| [ardumaker-domain-email](skills/ardumaker-domain-email/SKILL.md) | Domains, DNS records, mailboxes |
| [ardumaker-projects](skills/ardumaker-projects/SKILL.md) | Projects, stages, tasks, checklists, meetings, trash |

## What an agent can and cannot do

Every call runs with the permissions of the person who approved the connection, narrowed to the
scope they chose, and is recorded in that person's activity log. A connection can be read-only.

Some actions are never available to an agent, whatever the scope: deleting a project, deleting a
VPS, and adding, removing or changing the role of a project member.

Tools that create billable resources (a VPS, a mailbox, a prepaid service) charge the account
they run on. Agents are told to confirm those with you first.

## What is in this repository

| Path | For |
|---|---|
| `.claude-plugin/` | Claude plugin manifest and marketplace catalog |
| `.codex-plugin/`, `.agents/plugins/` | Codex plugin manifest and marketplace catalog |
| `.cursor-plugin/` | Cursor plugin manifest |
| `gemini-extension.json`, `GEMINI.md` | Gemini CLI extension |
| `plugin.json`, `mcp.json` | Agent Plugins portable format |
| `.mcp.json` | MCP server definition shared by the plugin manifests |
| `server.json` | Official MCP Registry manifest (`com.ardumaker/mcp`) |
| `skills/` | Agent Skills |
| `docs/tools.md` | Tool reference, generated from the server's catalog |
| `docs/publishing.md` | How this server is published to the MCP Registry |

This repository holds no server code: the server is hosted by ArduMaker.

## Support

- Documentation: <https://ardumaker.com/mcp/docs/>
- Contact: <developer@ardumaker.com>
- Privacy policy: <https://ardumaker.com/privacidad/>
- Terms of service: <https://ardumaker.com/terminos/>

An agent can also file a problem directly with the `report_bug` tool.

## License

[MIT](LICENSE) for the manifests, skills and documentation in this repository. Use of the hosted
service is governed by ArduMaker's terms of service.
