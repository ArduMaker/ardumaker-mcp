# ArduMaker MCP tools

334 tools in 43 groups, served at `https://mcp.ardumaker.com/mcp`.

This file is generated from the server's catalog. The live, always-current version is
<https://mcp.ardumaker.com/tools.json>.

Narrower endpoints serve subsets, with the same sign-in:

| Endpoint | What it serves |
|---|---|
| `https://mcp.ardumaker.com/mcp` | Everything this server exposes. |
| `https://mcp.ardumaker.com/mcp/vps` | VPS lifecycle, domains and nginx, Linux users, systemd, scheduled tasks, databases, GitHub deploys, SSH tunnels and logs. |
| `https://mcp.ardumaker.com/mcp/projects` | Projects, stages, tasks, checklists, comments, attachments, folders, calendar, meetings, linked infrastructure, trash and bug reports. |
| `https://mcp.ardumaker.com/mcp/infra` | Email, domains and DNS, blogs, company billing status, RouterIA and SearchAPI keys, and the WhatsApp sandbox. |
| `https://mcp.ardumaker.com/mcp/wordpress` | WordPress sites: content, Elementor, WooCommerce, plugins, users, files, wp-cli, database, backups, staging and browser checks. |
| `https://mcp.ardumaker.com/mcp/core` | The essentials in about forty tools: see your servers, apps, domains and projects, deploy and install apps, read logs, and manage tasks. Nothing here buys a server or runs free-form shell or SQL. |

## Groups

- [API keys](#api-keys) (4)
- [Attachments](#attachments) (8)
- [Blogs](#blogs) (14)
- [Bugs](#bugs) (3)
- [Calendar](#calendar) (2)
- [Checklist](#checklist) (5)
- [Cloud – Apps](#cloud--apps) (19)
- [Cloud – Backups](#cloud--backups) (6)
- [Cloud – Catalog](#cloud--catalog) (4)
- [Cloud – Databases](#cloud--databases) (15)
- [Cloud – Domains & port forwards](#cloud--domains--port-forwards) (12)
- [Cloud – GitHub deploy](#cloud--github-deploy) (6)
- [Cloud – GitHub deploy logs](#cloud--github-deploy-logs) (4)
- [Cloud – Linux users](#cloud--linux-users) (5)
- [Cloud – Logs & network](#cloud--logs--network) (4)
- [Cloud – SSH tunnel initiator](#cloud--ssh-tunnel-initiator) (8)
- [Cloud – SSH tunnel receiver](#cloud--ssh-tunnel-receiver) (6)
- [Cloud – Scheduled tasks](#cloud--scheduled-tasks) (6)
- [Cloud – Systemd services](#cloud--systemd-services) (6)
- [Cloud – VPS](#cloud--vps) (14)
- [Comments](#comments) (4)
- [Company](#company) (5)
- [Domains & DNS](#domains--dns) (8)
- [Email](#email) (39)
- [Flows](#flows) (4)
- [Folders](#folders) (4)
- [GitHub](#github) (6)
- [Health](#health) (4)
- [Logs](#logs) (1)
- [Meetings](#meetings) (5)
- [Members](#members) (1)
- [Prepaid](#prepaid) (3)
- [Projects](#projects) (7)
- [RAG](#rag) (6)
- [Recordings](#recordings) (16)
- [Resources](#resources) (1)
- [RouterIA](#routeria) (5)
- [SearchAPI](#searchapi) (6)
- [Stages](#stages) (6)
- [Tasks](#tasks) (6)
- [Trash](#trash) (4)
- [WhatsApp sandbox](#whatsapp-sandbox) (13)
- [WordPress](#wordpress) (29)

## API keys

| Tool | Access | What it does |
|---|---|---|
| `create_api_key` | write | Creates a personal API key: a token for a script to call the REST API as the person who authorized you, limited by scope, sections, read-only, IPs and expiry (max 365 days). |
| `get_api_key_activity` | read | Shows what a personal API key did, newest first: method, route, status, result, reason, duration and IP. |
| `list_api_keys` | read | Lists the personal API keys you can see (the token is never included, only its prefix). |
| `revoke_api_key` | write | Revokes a personal API key at once (scripts using it get 401). |

## Attachments

| Tool | Access | What it does |
|---|---|---|
| `create_attachment` | write | Creates an attachment: external link (type='link', requires url), text note (type='nota', requires content), or metadata for an external resource ('pdf'/'video'/'foto'/'otro', requires url — this tool doesn't upload b… |
| `create_upload_link` | write | One-time link to upload files without sending bytes through MCP: blog media, project attachments, a company logo (PNG/JPG) or RAG files. |
| `delete_attachment` | write | Deletes an attachment and its comments. |
| `get_attachment` | read | Full detail of a single attachment, including a note's text. |
| `list_attachments` | read | Lists a project's attachments as METADATA ONLY (id, nombre, tipo, carpeta, size, dates), newest first, with `total` for paging (limit default 50, max 200). |
| `move_attachments` | write | Moves attachments and notes to another folder of the same project (folder_id null = no folder) WITHOUT recreating them: id, content, files and comments stay. |
| `read_attachment_file` | read | Reads the TEXT of a file attached to a project (the `archivos` that get_attachment lists): a PDF by pages (start_page, pages up to 20), a Word .docx or a plain-text file (txt, md, csv, json...) by characters (text_off… |
| `update_attachment` | write | Edits an attachment's name and/or content (only on tipo='nota'), or moves it to another folder of the same project with folder_id (null = no folder) keeping its id, comments and files. |

## Blogs

| Tool | Access | What it does |
|---|---|---|
| `add_blog_section` | write | Adds a NEW content section to a blog (section_key: letters/numbers/underscores only, e.g. |
| `create_blog` | write | Creates a blog post in DRAFT status — publishing is a separate, deliberate step (see publish_blog). |
| `create_blog_media` | write | Uploads a file to a blog from base64-encoded content (MCP tools can't send raw multipart files) — max 10MB decoded, allowed extensions: images (jpg/jpeg/png/gif/webp), video (mp4/ webm/ogg), audio (mp3/wav), documents… |
| `delete_blog_media` | write, destructive | Deletes an uploaded file from a blog. |
| `delete_blog_section` | write, destructive | Removes a content section from a blog. |
| `get_blog` | read | Full detail of a blog post by id, slug, or title (in that order — passing `lang` also tries the translated title). |
| `get_my_blog` | read | Full detail of one of the agent owner's own blogs, any status. |
| `list_blog_media` | read | Lists every file already uploaded to a blog (not just the ones referenced in a section) — use this to discover existing assets before referencing one in add_blog_section or cover_image. |
| `list_blogs` | read | Lists PUBLISHED blogs only (public view) — most recently published first. |
| `list_my_blogs` | read | Lists ALL of this agent owner's blogs, including drafts and archived ones. |
| `publish_blog` | write | Publishes a blog — from this point it's publicly visible and appears in list_blogs/the sitemap. |
| `translate_blog` | write | Translates a blog's title and text sections (default languages: es/en/pt — pass a subset to only translate those). |
| `unpublish_blog` | write | Archives a blog (removes it from public listings). |
| `update_blog` | write | Edits a blog's title/description/tags/cover_image (cover_image is a filename already uploaded via create_blog_media). |

## Bugs

| Tool | Access | What it does |
|---|---|---|
| `get_bug` | read | Full detail of one of your bug reports: what was filed, the status timeline with dates, and the team's replies. |
| `list_my_bugs` | read | The bug reports you filed, and where each one stands. |
| `report_bug` | write | Files a bug report. |

## Calendar

| Tool | Access | What it does |
|---|---|---|
| `get_availability` | read | Checks whether several project members are free for a specific time slot (must fall on the same local day) — returns, per person, whether they're available and their real free blocks that day, plus the intersection co… |
| `get_project_calendar` | read | The project's calendar: dated tasks grouped day by day + project meetings for each day. |

## Checklist

| Tool | Access | What it does |
|---|---|---|
| `add_checklist_item` | write | Adds an item to a task's checklist. |
| `delete_checklist_item` | write | Deletes a checklist item from a task. |
| `list_checklist_items` | read | Lists a task's checklist items in order. |
| `update_checklist_in_bulk` | write | Creates, edits and deletes many checklist items in ONE call, with the same per-element rules as update_stages_in_bulk. |
| `update_checklist_item` | write | Edits a checklist item (text/done/order/referenced adjuntos). |

## Cloud – Apps

| Tool | Access | What it does |
|---|---|---|
| `call_n8n_mcp` | write | Calls one tool of the MCP built into an n8n app (for example search_workflows or execute_workflow) through ArduMaker, with your user's access to that VPS. |
| `change_app_ip_list` | write | Sets the IP allowlist of a database's external TCP access (shared by every database of the same engine). |
| `control_app` | write | Queues an action on an app, the same ones its allowed_actions offers: start, stop, restart, redeploy, rollback, reconfigure (apply the saved deploy configuration without pulling), update, close (ends a terminal), reco… |
| `get_app` | read | One app with its identity, components, last operation and allowed actions. |
| `get_app_access` | read | External access of an app without secrets: host, port, TLS, allowed IP ranges and state. |
| `get_app_catalog` | read | Which app types can be installed on a VPS right now and, for each one that cannot, why. |
| `get_app_deploy_config` | read | The deploy configuration of a git app: the `config` document its deploys run from (phases, processes, env names without values, autodeploy). |
| `get_app_git_assistant` | read | Git deploy helper, like the dashboard: no repo_id → repos your linked GitHub can read; repo_id → its branches; repo_id + branch → detected framework, build/start and, with vps_id, a free port (then install_app type gi… |
| `get_app_operation` | read | State of an Apps operation by its operation_id (install, action, retry, refresh, IP allowlist), including ones started from the dashboard: steps, progress, error and whether it is retryable. |
| `get_app_preflight` | read | Binding pre-check before install_app: whether this type can be installed on this VPS now (plan, memory, disk, OS, existing apps) and every blocking reason with its next step. |
| `get_n8n_mcp` | read | Lists the tools of the MCP built into an n8n app (search and run workflows, executions, credentials list...), with their parameters. |
| `install_app` | write | Queues the install of an app on an existing, active VPS of the company (it never buys a server). |
| `list_company_apps` | read | Lists the Apps (databases, repos, n8n, Docker, terminals...) of a company, only on the VPS this agent can see, with each server's app count. |
| `refresh_apps` | write | Queues a scan that reconciles the Apps inventory with what really runs on a VPS (or on every active VPS you can see). |
| `retry_app_operation` | write | Re-queues a failed Apps operation whose `retryable` is true; the runner resumes from the step that failed. |
| `reveal_app_credential` | write | SECRET. |
| `revoke_app_access` | write, destructive | Closes the external TCP access of a database: removes the listener and firewall rules of the whole engine (every database of that engine loses it). |
| `save_app_deploy_config` | write | Replaces the deploy configuration of a git app with `config`. |
| `uninstall_app` | write, destructive | Uninstalls an app (unpublishes its web, closes its own TCP access, removes what Apps installed). |

## Cloud – Backups

| Tool | Access | What it does |
|---|---|---|
| `configure_vps_backups` | write | Turns the weekly automatic backups of a VPS on or off. |
| `create_vps_backup` | write | Queues an out-of-schedule backup of a VPS. |
| `create_vps_backup_download` | write | Requests a downloadable copy of a backup. |
| `get_vps_backup` | read | Full detail of one backup copy: what it contains, per its manifest. |
| `get_vps_backup_download_status` | read | How the download of a backup is going: 'pending', 'staging', 'ready', 'expired' or 'failed'. |
| `list_vps_backups` | read | Lists the backup copies of a VPS, newest first. |

## Cloud – Catalog

| Tool | Access | What it does |
|---|---|---|
| `get_functions_by_system` | read | The compatibility table: every VPS feature, where it runs, what it requires and its state on each known OS. |
| `get_vps_options` | read | Where a VPS of this plan can be created: locations, storage types and their performance. |
| `list_companies` | read | Lists the companies the user (who authorized this agent) administers or is a member of — use this to discover the company_id values other cloud tools require. |
| `list_vps_plans` | read | Lists the VPS plans this user is entitled to: public ones plus those of schools they belong to (all for system admins). |

## Cloud – Databases

| Tool | Access | What it does |
|---|---|---|
| `count_vps_db_rows` | read | Exact COUNT(*), with the same filter as read_vps_db_rows. |
| `delete_vps_db_row` | write, destructive | Deletes ONE row by complete primary key. |
| `describe_vps_db_table` | read | Columns (with a normalized type that is the same for both engines), nullability, primary key, foreign keys and indexes. |
| `explain_vps_db_sql` | read | EXPLAIN of a query, in each engine's own format (they are not comparable, and forcing a common shape would make both useless). |
| `insert_vps_db_row` | write | Inserts ONE row. |
| `list_vps_databases` | read | Lists the databases of an engine, with size and encoding. |
| `list_vps_db_engines` | read | Lists the database engines installed on a VPS (PostgreSQL, MySQL/MariaDB), their port, version and whether they are running. |
| `list_vps_db_operation_history` | read | The log of destructive operations run against this VPS's databases: who, when, which statement, on which object, and whether it came from the web interface or from an agent. |
| `list_vps_db_tables` | read | Lists tables and views of a database, with an estimated row count (free: it comes from the engine's own statistics, it does not run COUNT(*)). |
| `query_vps_db_sql` | read | Runs a READ-ONLY SQL query, one single statement. |
| `read_vps_db_rows` | read | One page of rows, WITHOUT writing SQL. |
| `run_vps_db_ddl` | write, destructive | Runs ONE DDL statement (CREATE / ALTER / DROP / TRUNCATE ...). |
| `save_vps_db_credential` | write | Stores the engine credentials when the client changed them by hand. |
| `test_vps_db_connection` | read | Checks that the backend can actually reach that engine on the VPS and log in. |
| `update_vps_db_row` | write, destructive | Updates ONE row, identified by its COMPLETE primary key. |

## Cloud – Domains & port forwards

| Tool | Access | What it does |
|---|---|---|
| `activate_vps_domain` | write | Publishes a domain on the host: verifies DNS, issues the SSL certificate if needed and points the host's reverse proxy at this VPS. |
| `change_vps_port_ip_policy` | write | Admin. |
| `create_vps_domain` | write | Creates a Cloudflare DNS record for a subdomain of the default ArduMaker zone, pointing at this VPS. |
| `create_vps_port_forward` | write | Creates a TCP/UDP port forward to a port inside the VPS. |
| `delete_vps_domain` | write, destructive | Deletes a domain: removes its Cloudflare DNS record (if under the default zone) and its nginx configuration. |
| `delete_vps_port_forward` | write, destructive | Deletes a specific port forward from a VPS (device_name comes from list_vps_port_forwards). |
| `get_vps_domain_nginx` | read | Reads the raw nginx config file for a domain on this VPS. |
| `get_vps_port_ip_policy` | read | Who can reach each port forward of a VPS: the global IP policy and, per port, its own and the effective one (todos, solo or excluir + IPs). |
| `list_vps_domains` | read | Lists domains configured in nginx that belong to this VPS. |
| `list_vps_port_forwards` | read | Lists TCP/UDP port forwards (proxy devices) configured for a VPS. |
| `update_vps_domain_nginx` | write, destructive | Overwrites the raw nginx config file for a domain on this VPS (full replace, not a merge) and reloads nginx. |
| `verify_vps_domain` | read | Checks whether a domain's DNS already points to the VPS's host — call this before activate_vps_domain. |

## Cloud – GitHub deploy

| Tool | Access | What it does |
|---|---|---|
| `create_vps_github_repo` | write | Creates a GitHub repo with the user's linked account (any member with access to the VPS). |
| `delete_vps_github_repo` | write, destructive | Unlinks a GitHub repo from a VPS and removes its files. |
| `get_vps_github_repo` | read | Full detail of a GitHub repo deployed on a VPS, with its `autodeploy` flag and its last deploys (`last_runs`: origin, commits, result and how each phase went). |
| `link_vps_github_repo` | write | Links a GitHub repo to a VPS and starts cloning it — returns immediately with status='creating', the clone runs in the background (check status via get_vps_github_repo). |
| `list_vps_github_repos` | read | Lists GitHub repos deployed on a VPS. |
| `update_vps_github_repo` | write | Updates a GitHub repo's deploy configuration. |

## Cloud – GitHub deploy logs

| Tool | Access | What it does |
|---|---|---|
| `get_vps_github_repo_commit` | read | Full detail of one commit received for a repo deployed on a VPS. |
| `get_vps_github_repo_log` | read | Full detail of one deploy-log entry (includes the executed command and its output). |
| `list_vps_github_repo_commits` | read | Lists commits received for a repo deployed on a VPS (most recent first). |
| `list_vps_github_repo_logs` | read | Lists deploy-log entries for a repo deployed on a VPS. |

## Cloud – Linux users

| Tool | Access | What it does |
|---|---|---|
| `create_vps_user` | write | Creates a new Linux user account on a VPS. |
| `delete_vps_user` | write, destructive | Deletes a Linux user account from a VPS. |
| `get_vps_user` | read | Gets info about a specific Linux user on a VPS. |
| `list_vps_users` | read | Lists the Linux user accounts on a VPS. |
| `update_vps_user` | write | Updates a Linux user's password and/or sudo membership on a VPS. |

## Cloud – Logs & network

| Tool | Access | What it does |
|---|---|---|
| `get_vps_network_status` | read | Live network state of a VPS: network interfaces, WireGuard peers, Tailscale IP. |
| `get_vps_nginx_logs` | read | Reads nginx logs for a domain on a VPS. |
| `get_vps_systemd_logs` | read | Reads journalctl logs for a systemd service running on a VPS. |
| `get_vps_task_logs` | read | Reads logs for a scheduled task on a VPS. |

## Cloud – SSH tunnel initiator

| Tool | Access | What it does |
|---|---|---|
| `configure_vps_tunnel_initiator` | write | Installs this VPS as an SSH tunnel initiator (installs autossh, generates an ed25519 keypair). |
| `control_vps_tunnel` | write | Starts, stops, or restarts a single SSH tunnel. |
| `create_vps_tunnel` | write | Creates an outbound SSH tunnel from this VPS (initiator) to a remote host's receiver. |
| `delete_vps_tunnel` | write, destructive | Deletes a single SSH tunnel from this VPS (initiator). |
| `delete_vps_tunnel_initiator` | write, destructive | Uninstalls the SSH tunnel initiator role from this VPS. |
| `get_vps_tunnel` | read | Full detail of one SSH tunnel, including its live systemd status. |
| `get_vps_tunnel_initiator_status` | read | Status of the SSH tunnel initiator role on this VPS: install progress/failure, or (once installed) its public key (to authorize on a receiver) and tunnel count. |
| `list_vps_tunnels` | read | Lists SSH tunnels this VPS (as initiator) has configured toward other hosts. |

## Cloud – SSH tunnel receiver

| Tool | Access | What it does |
|---|---|---|
| `add_vps_tunnel_receiver_key` | write | Authorizes a public SSH key to open tunnels into this VPS's receiver. |
| `configure_vps_tunnel_receiver` | write | Installs this VPS as an SSH tunnel receiver (accepts incoming tunnels on port 2222). |
| `delete_vps_tunnel_receiver` | write, destructive | Uninstalls the SSH tunnel receiver role from this VPS (removes the tunnel user and its authorized keys). |
| `delete_vps_tunnel_receiver_key` | write, destructive | Revokes an authorized SSH key from this VPS's tunnel receiver. |
| `get_vps_tunnel_receiver_status` | read | Status of the SSH tunnel receiver role on this VPS: install progress/failure, or (once installed) the connection string other VPS use to tunnel into it. |
| `list_vps_tunnel_receiver_keys` | read | Lists the public SSH keys authorized to open tunnels into this VPS's receiver. |

## Cloud – Scheduled tasks

| Tool | Access | What it does |
|---|---|---|
| `control_vps_task` | write | Runs an action on a scheduled task: 'start' runs its command once, right now; 'stop' interrupts that run; 'enable'/'disable' toggle the automatic schedule. |
| `create_vps_task` | write | Creates a scheduled task on a VPS. |
| `delete_vps_task` | write, destructive | Deletes a scheduled task from a VPS. |
| `get_vps_task` | read | Full detail of a scheduled task on a VPS: service+timer content, status, next/last run. |
| `list_vps_tasks` | read | Lists scheduled tasks (systemd timers) configured on a VPS. |
| `update_vps_task` | write | Updates a scheduled task's command and/or schedule (at least one required). |

## Cloud – Systemd services

| Tool | Access | What it does |
|---|---|---|
| `control_vps_service` | write, destructive | Runs a systemctl action on a systemd service inside a VPS. |
| `create_vps_service` | write | Creates a new systemd service inside a VPS from a raw unit-file content string. |
| `delete_vps_service` | write, destructive | Deletes a systemd service inside a VPS (stops, disables, removes the unit file). |
| `get_vps_service` | read | Full detail of a systemd service inside a VPS: unit file content, live status. |
| `list_vps_services` | read | Lists systemd services running/configured inside a VPS. |
| `update_vps_service` | write | Overwrites a systemd service's unit file content (full replace) inside a VPS. |

## Cloud – VPS

| Tool | Access | What it does |
|---|---|---|
| `change_vps_plan` | write | Changes a VPS's plan (resizes CPU/RAM/disk). |
| `control_vps` | write, destructive | Starts, stops, or restarts a VPS. |
| `create_vps` | write | Creates a new VPS (only company admins or system admins). |
| `get_vps` | read | Full detail of a VPS. |
| `get_vps_command_history` | read | What shell commands were run on this VPS, by whom, and what they returned — including the ones a guard refused. |
| `get_vps_functions` | read | Which features this VPS supports, given the OS its agent reports. |
| `get_vps_status` | read | Live system status of a VPS — CPU, memory, disk, uptime, running services — read from the machine itself, plus the stored record (plan, IP, domains, status). |
| `list_all_vps` | read | Every VPS you can reach, across ALL the companies of your user, in one call: id, nombre, slug, status, company_id and company_name. |
| `list_vps` | read | Lists the VPS instances of a company, visible to the user (respects each VPS's allowed_members/excluded_members). |
| `read_vps_file` | read | Reads a file of the VPS in chunks: `tamano`, the chunk from `offset`, `siguiente_offset` and `fin`. |
| `redeploy_github_repo` | write | Triggers a git pull + redeploy of a repo already linked to a VPS. |
| `run_vps_command` | write, destructive | Runs a one-shot shell command on the VPS and returns its output. |
| `update_vps` | write | Updates a VPS's name and/or moves it to another company (target_company_id — resets access lists), and/or manages its allowed_members/excluded_members lists (each accepts a list of user ids of people who must already … |
| `write_vps_file` | write, destructive | Writes a file on the VPS in chunks: the first call starts it, the following ones go with append=true. |

## Comments

| Tool | Access | What it does |
|---|---|---|
| `change_attachment_comment_secret` | write | Marks/unmarks an attachment comment as secret (its `texto` is only ever its author or a project admin). |
| `comment_task` | write | Comments on a task, optionally referencing attachments already uploaded to the project (attachment_ids) — this tool doesn't upload new files, only text + references. |
| `list_attachment_comments` | read | Lists an attachment's comments in chronological order. |
| `list_task_comments` | read | Lists a task's comments in chronological order, including any referenced or attached media/adjuntos. |

## Company

| Tool | Access | What it does |
|---|---|---|
| `create_company` | write | Creates a company with you as member and admin. |
| `get_company` | read | Company profile: id/name/slug/status/avatar/admins/members/created_at. |
| `get_company_period_usage` | read | Company's payment/expense history (HistorialPago), optionally bounded by date range ('YYYY-MM-DD', both optional — omit both for the full history). |
| `get_company_verification_status` | read | Identity verification status: verificado/requiere_verificacion/necesita_verificar/ datos_fiscales_completos. |
| `list_company_services` | read | Lists a company's active contracted services (what's billed, at what price) — not payment methods or invoices. |

## Domains & DNS

| Tool | Access | What it does |
|---|---|---|
| `create_company_domain` | write | Registers a domain for a company: creates its Cloudflare zone and the local record. |
| `create_dns_record` | write | Creates a DNS record. |
| `delete_company_domain` | write, destructive | Deletes a domain. |
| `get_company_domain` | read | Full detail of a domain, including its live Cloudflare zone status (connected, name servers) — best-effort: if Cloudflare can't be reached, the domain data still comes back with cloudflare_error explaining why. |
| `get_domain_ns_status` | read | Checks the domain's nameserver/connection status live against Cloudflare and updates the stored ns_status. |
| `list_company_domains` | read | Lists a company's active domains (Cloudflare zones). |
| `list_dns_records` | read | Lists every DNS record configured for a domain in Cloudflare. |
| `update_dns_record` | write, destructive | Overwrites a DNS record (full replace, not a merge — record_id comes from list_dns_records). |

## Email

| Tool | Access | What it does |
|---|---|---|
| `create_email_account` | write | Creates a mailbox on a verified email domain. |
| `create_email_alias` | write | Creates a personal alias that delivers into this mailbox. |
| `create_email_api_key` | write | Creates an email API key: the credential a program uses to send from the company's bot accounts and read what they received. |
| `create_email_bot_account` | write | Creates a bot account (an address a program sends from and receives at) on an email domain, with its real mailbox. |
| `create_email_domain` | write | Registers a new email domain on Mailcow for a company, with its plan (the mailboxes of the domain use the domain's plan). |
| `create_email_domain_alias` | write | Creates a domain-level forwarding alias — address must belong to the domain, goto is where it forwards to (any address, including outside the domain). |
| `create_email_filter` | write | Creates a Sieve filter for a mailbox. |
| `create_email_folder` | write | Creates an IMAP folder under the given parent (default INBOX). |
| `delete_email_alias` | write, destructive | Deletes one of this mailbox's personal aliases. |
| `delete_email_bot_account` | write, destructive | Removes a bot account and stops billing it. |
| `delete_email_domain` | write, destructive | Deletes an email domain. |
| `delete_email_domain_alias` | write, destructive | Deletes a domain-level forwarding alias. |
| `delete_email_filter` | write, destructive | Deletes a Sieve filter. |
| `get_email_account` | read | Full detail of a mailbox (never includes the password). |
| `get_email_api` | read | How to use the email API from a program: base URL, endpoints, auth header and limits. |
| `get_email_domain` | read | Full detail of an email domain, including its DNS verification state and the DNS records it expects. |
| `get_email_domain_stats` | read | Live Mailcow usage stats for an email domain (mailbox count, quota usage, etc.). |
| `get_email_message` | read | Retrieves ONE message's FULL content — subject, sender/recipients, and the complete body_text/body_html, plus attachment metadata (not the attachment bytes themselves). |
| `get_email_queue` | read | The outgoing email queue of a company, or of one of its mailboxes: how many are waiting, being sent, sent and failed in the last 24 h, how long the oldest has waited, and the latest messages with their status and erro… |
| `get_email_send` | read | One mail sent with the email API, by the `id` from list_email_sends: its status, the error if it failed, and when it was queued and sent. |
| `list_email_accounts` | read | Lists active mailboxes on an email domain. |
| `list_email_aliases` | read | Lists a mailbox's personal forwarding aliases (addresses that deliver into this mailbox). |
| `list_email_api_keys` | read | Lists the company's active email API keys with their scope (a whole domain or specific bot accounts) and permission. |
| `list_email_bot_accounts` | read | Lists the bot (automated) accounts on an email domain. |
| `list_email_domain_aliases` | read | Lists domain-level (catch-all style) forwarding aliases — not a specific mailbox's personal aliases, see list_email_aliases for those. |
| `list_email_domains` | read | Lists a company's active email domains (Mailcow), with DNS verification status and mailbox count/limit. |
| `list_email_filters` | read | Lists a mailbox's Sieve filters (inbox rules). |
| `list_email_folders` | read | Lists a mailbox's IMAP folders (with unread/total counts), as a tree under INBOX. |
| `list_email_messages` | read | Lists messages in a mailbox folder (metadata only — subject/from/to/date/read/has_attachments, no body). |
| `list_email_plans` | read | Lists the email plans: the values for `plan_id` in create_email_account and update_email_account_quota (user plans) and in create_email_bot_account (bot plans). |
| `list_email_sends` | read | Lists the mail sent with the email API, newest first: `status` (queued, sending, sent or failed), the `error` of the failed ones, and when it was queued and sent. |
| `mark_email_read` | write | Marks a message as read (\Seen flag). |
| `revoke_email_api_key` | write, destructive | Revokes an email API key: it stops working immediately and cannot be turned back on. |
| `rotate_email_api_key_token` | write, destructive | Gives an email API key a new token, keeping its name, scope and permission. |
| `rotate_email_bot_account_token` | write, destructive | Gives a bot account a new token. |
| `send_email` | write | Sends an email from a mailbox (synchronous — waits for the real SMTP result, no queueing). |
| `update_email_account_quota` | write | Changes a mailbox's plan (and with it, its storage quota). |
| `update_email_bot_account` | write | Renames a bot account: the name the people who receive its mail see, on the bot and on its mailbox. |
| `verify_email_domain_dns` | write | Re-checks the domain's MX/SPF/DKIM/DMARC records live and updates dns_verified. |

## Flows

| Tool | Access | What it does |
|---|---|---|
| `configure_tunnel_between_vps` | write, destructive | Sets up an SSH tunnel between TWO VPS, end to end, in ONE call. |
| `create_project_with_stages` | write | Creates a project with all its stages in ONE call, instead of create_project followed by one create_stage per stage. |
| `publish_repo_to_domain` | write, destructive | Publishes a GitHub repo on a domain with SSL, end to end, in ONE call. |
| `setup_domain_email` | write, destructive | Sets up an email domain and its mailboxes in ONE call: create_email_domain → verify_email_domain_dns → one create_email_account per mailbox. |

## Folders

| Tool | Access | What it does |
|---|---|---|
| `create_folder` | write | Creates a folder to organize the project's attachments. |
| `delete_folder` | write | Deletes a folder. |
| `list_folders` | read | Lists a project's folders. |
| `update_folder` | write | Renames a folder. |

## GitHub

| Tool | Access | What it does |
|---|---|---|
| `create_github_repo` | write | Creates a GitHub repo with the user's linked account and links it to the project in the same call (`vinculo` is what link_github_repo returns). |
| `get_github_owners` | read | Where the linked GitHub account can create a repo: the user and their organizations (the `owner` of create_github_repo and create_vps_github_repo). |
| `get_repo_commit` | read | Full detail of one registered commit of a project's linked repo, including the complete message body. |
| `link_github_repo` | write | Links a GitHub repo to the project (repo_full_name: 'owner/repo') — only registers its commits via webhook, doesn't clone or deploy anything. |
| `list_repo_commits` | read | Lists the registered commits of a linked repo (most recent first), one line each: sha, the commit's FIRST LINE, author and date. |
| `unlink_github_repo` | write, destructive | Unlinks a GitHub repo from the project (deletes its registered commits; tries to delete the webhook on GitHub, best-effort). |

## Health

| Tool | Access | What it does |
|---|---|---|
| `get_initial_context` | read | Everything you need to know about YOURSELF before doing anything else: which human authorized this session, what scope they granted (read-only or not, all projects or a selection, all VPS or a selection), the companie… |
| `get_operation` | read | Whether something long-running has finished, for ANY of them: creating a VPS, cloning a repo, activating a domain with SSL, installing a tunnel role. |
| `ping` | read | Smoke-test tool, no authentication required — confirms the MCP server is alive. |
| `search_tools` | read | Finds tools of this server by what they do, across ALL its endpoints, without loading the whole catalogue. |

## Logs

| Tool | Access | What it does |
|---|---|---|
| `get_project_logs` | read | Activity history within the project (most recent first). |

## Meetings

| Tool | Access | What it does |
|---|---|---|
| `cancel_meeting` | write, destructive | Cancels a project meeting for ALL of its participants (deletes their personal copies and the mirrors in Google Calendar). |
| `create_meeting` | write | Creates a project meeting with one or more participants (same local day). |
| `get_meeting` | read | Full detail of a single meeting, including its participants. |
| `list_meetings` | read | Lists the project's meetings (most recent first is NOT guaranteed — ordered by fecha_inicio). |
| `update_meeting` | write | Edits a meeting's title/description/time/participants (passing member_ids replaces the ENTIRE participant list). |

## Members

| Tool | Access | What it does |
|---|---|---|
| `list_project_members` | read | Lists a project's members (read-only — an MCP agent can never add, remove, or change a member's role). |

## Prepaid

| Tool | Access | What it does |
|---|---|---|
| `change_prepaid_renewal` | write | Turns on/off the automatic renewal of a service's current prepaid block. |
| `create_service_prepaid` | write | Pays a monthly service for 6, 12 or 18 months at once, with discount. |
| `get_service_prepaid` | read | Prepaid status of a billed service: the block covering today (`vigente`, null = billed monthly) and what 6/12/18 months would cost today with their discount (`cotizaciones`). |

## Projects

| Tool | Access | What it does |
|---|---|---|
| `create_project` | write | Creates a new project (with an initial "Etapa 1" stage / "Tarea 1" task). |
| `get_project` | read | Full detail of a project: members, VPS, GitHub repos, and stages. |
| `get_project_dashboard` | read | How a project and each subproject you can see are going: avance, stages and tasks (done, overdue), members, resources, repos, last activity and next due dates, plus `totales`. |
| `list_projects` | read | Lists the projects visible to the user who authorized this agent (all of the human owner's projects, or only the scope chosen when connecting — see get_initial_context). |
| `move_between_projects` | write | Moves items from project project_id to another project of the SAME tree, atomically. |
| `search_project` | read | Finds stages, tasks and attachments of a project by exact `slug` or by `text` (name, slug, description or note text), without listing everything. |
| `update_project` | write | Updates a project's name/description/status/empresas. |

## RAG

| Tool | Access | What it does |
|---|---|---|
| `add_rag_source` | write | Adds a web page (`url`, crawled and re-read on schedule) or a pasted text to a RAG. |
| `create_rag` | write | Creates a RAG (company admins). |
| `get_rag` | read | One RAG: settings, plan, sources by state and whether it has its AI key. |
| `list_rag_sources` | read | A RAG's sources with their state, and the API URLs to download each file or text and the whole RAG as a ZIP (needs a personal API key: create_api_key, sent as Bearer). |
| `list_rags` | read | Lists a company's RAGs (knowledge bases), newest first, with `total` for paging (limit default 50, max 200): public id, language, visibility, state. |
| `query_rag` | read | Asks a RAG. |

## Recordings

| Tool | Access | What it does |
|---|---|---|
| `add_recording_image` | write | Uploads a photo, screenshot or DIAGRAM to a recording so create_recording_clip can put it on top of the video (`images`). |
| `create_recording_clip` | write | Edits a recording into a downloadable file with an EDL, rendered on the server (you never download or run ffmpeg). |
| `create_task_from_recording_proposal` | write | Turns one of the possible tasks of a recording's summary into a real task of its project, in the stage stage_id, linked to the moment it was said. |
| `delete_recording` | write, destructive | Deletes a recording: it disappears at once from every list, search and player (yours and everyone else's) and its media, transcript and summary are purged after 30 days. |
| `delete_recording_clip` | write, destructive | Deletes a clip made from a recording (and its file); if it was still rendering, the worker stops. |
| `get_recording` | read | One recording, at the detail you need to edit it. |
| `get_recording_clip` | read | Shows how a clip of a recording is doing (state: queued, processing, ready, failed; progress 0-100) and, when it is ready, `url_de_descarga` (and `urls_de_archivos` for srt, vtt and chapters, with `outputs.chapters.te… |
| `get_recording_frame` | read | Shows you the EXACT frame of a recording's video at `at_ms`, as an image, so you can SEE it before editing: read code on screen, pick a zoom region or a zone to hide. |
| `list_recordings` | read | Lists recorded meetings (ArduMaker Meetings), newest first, with `total` for paging (limit default 50, max 200): one project with project_id, else every project in your scope plus the private profile of the person who… |
| `move_recording` | write, destructive | Moves a recording to another project WITHOUT copying it: it keeps its id, media and transcript, and from then on only the destination's permissions apply (the previous audience loses access). |
| `read_recording_transcript` | read | Reads a recording's transcript in order, by page (limit default 50, max 200) and/or by time range (from_ms, to_ms: milliseconds from the start of the recording). |
| `retry_recording_processing` | write | Queues the recording again for transcription and summary, as the Retry button of the web does: use it when `processing_state` or `transcript_state` says it failed (for example, after the company loaded an AI key). |
| `search_recordings` | read | Searches a text (2+ characters) inside the transcripts you can see: one project with project_id, else every project in your scope. |
| `update_recording` | write | Renames a recording (up to 200 characters). |
| `update_recording_clip` | write | Keeps a clip as a permanent asset of the project (persistent=true: it never expires, e.g. |
| `update_recording_transcript` | write | Corrects what one segment of the transcript says (a name misheard, a wrong word). |

## Resources

| Tool | Access | What it does |
|---|---|---|
| `list_project_resources` | read | The platform resources linked to a project: VPS, domains, mailboxes and mail domains, each with the comment explaining what it is used for HERE. |

## RouterIA

| Tool | Access | What it does |
|---|---|---|
| `create_router_ia_key` | write | Creates a new OpenRouter API key for a company (admin only). |
| `get_router_ia_key` | read | Full detail of an OpenRouter API key (usage/limit/expenses), synced on read unless synced in the last 5 minutes — never includes the raw token. |
| `list_router_ia_keys` | read | Lists a company's OpenRouter API keys (never includes the raw token). |
| `reactivate_router_ia_key` | write | Re-enables a previously revoked API key — admin only. |
| `revoke_router_ia_key` | write | Revokes (disables) an API key — admin only. |

## SearchAPI

| Tool | Access | What it does |
|---|---|---|
| `create_search_api_token` | write | Creates a new SearchAPI token for a company (admin only). |
| `get_search_api_operation_costs` | read | Full cost breakdown for every active token of the company (all-time + rolling 24h/7d/30d windows), plus the current configured price per operation type. |
| `get_search_api_token` | read | Cost breakdown detail for one SearchAPI token — never includes the raw token value. |
| `list_search_api_tokens` | read | Lists a company's SearchAPI (Tavily) tokens with usage totals — never includes the raw token value. |
| `reactivate_search_api_token` | write | Re-enables a previously revoked SearchAPI token — admin only. |
| `revoke_search_api_token` | write | Revokes (deactivates) a SearchAPI token — admin only. |

## Stages

| Tool | Access | What it does |
|---|---|---|
| `create_stage` | write | Creates a stage within a project. |
| `delete_stage` | write | Deletes a stage and all of its tasks. |
| `get_stage` | read | Full detail of a single stage, including its full descripcion and its tasks (summary fields — use get_task for a task's own descripcion). |
| `list_stages` | read | Pages through a project's stages (summary fields) with `total`; while `hay_mas`, call again with offset=`siguiente_offset`. |
| `update_stage` | write | Updates a stage's name/description/order/dependencies, or moves it between the board's workflow columns with `status`. |
| `update_stages_in_bulk` | write | Creates, edits and deletes many stages in ONE call (max 100 elements in total). |

## Tasks

| Tool | Access | What it does |
|---|---|---|
| `create_task` | write | Creates a task. |
| `delete_task` | write | Deletes a task, its checklist and its comments (and removes any events already pushed to Google Calendar). |
| `get_task` | read | Full detail of a single task: descripcion, checklist, dependencies, comentarios_count and scheduling fields — list_tasks only returns summary fields, this is how an agent reads what a task actually asks for. |
| `list_tasks` | read | Pages through tasks (summary fields; get_task for detail) with `total`: one stage with stage_id, else the whole project. |
| `update_task` | write | Updates a task. |
| `update_tasks_in_bulk` | write | Creates, edits and deletes many tasks in ONE call, with the same per-element rules as update_stages_in_bulk. |

## Trash

| Tool | Access | What it does |
|---|---|---|
| `get_trash_item` | read | Full detail of ONE trash entry: object by object, exactly what that deletion took with it. |
| `list_deleted_projects` | read | Projects that are entirely in the trash and that the owner of this agent could restore. |
| `list_trash` | read | What was deleted in this project, who deleted it and when — one entry per DELETION, not per object: a deleted stage is a single entry whose `conteos` tell how many tasks, checklist items and comments went with it. |
| `restore_from_trash` | write | Undoes a deletion: brings back everything that trash entry took with it (and only that — anything that was already deleted before stays deleted). |

## WhatsApp sandbox

| Tool | Access | What it does |
|---|---|---|
| `configure_whatsapp_transcription` | write | Sets how the audios of a company's WhatsApp number are transcribed. |
| `create_whatsapp_sandbox_number` | write | Creates a sandbox contact for a WhatsApp number. |
| `create_whatsapp_webhook` | write | Adds an outgoing webhook to the company's WhatsApp account: the URL that receives the REAL messages and status changes of all its numbers. |
| `delete_whatsapp_sandbox_number` | write, destructive | Deletes a sandbox contact. |
| `delete_whatsapp_webhook` | write, destructive | Deletes an outgoing WhatsApp webhook. |
| `get_whatsapp_sandbox_number` | read | Retrieves one sandbox contact. |
| `list_whatsapp_numbers` | read | Lists a company's WhatsApp numbers, so you can find the `number_id` the sandbox tools need, plus the account's outgoing webhooks — the ones a simulated message goes to by default. |
| `list_whatsapp_sandbox_chat` | read | Reads the sandbox conversation, newest message first — including what the customer's bot replied. |
| `list_whatsapp_sandbox_numbers` | read | Lists the sandbox (test) contacts of a WhatsApp number. |
| `simulate_whatsapp_sandbox_message` | write | Fabricates an incoming WhatsApp message from a sandbox contact and puts it through the very same code path Twilio's webhook uses — so the system treats it as a real message. |
| `simulate_whatsapp_sandbox_status` | write | Moves an OUTGOING sandbox message to a delivery status, exactly as Twilio's status callback would. |
| `update_whatsapp_sandbox_number` | write | Updates a sandbox contact's display name, description or on/off state. |
| `update_whatsapp_webhook` | write | Changes an outgoing WhatsApp webhook; only what you pass changes. |

## WordPress

| Tool | Access | What it does |
|---|---|---|
| `change_wordpress_address` | write | Queues moving the site to another address: unpublishes the old one (DNS, proxy and its nginx block, and its www), publishes the new one with HTTPS and rewrites every URL of the site. |
| `configure_wordpress_email` | write, destructive | Outgoing email of the site: ver (never returns the password), configurar (host, port, secure tls/ssl, username, password, from_email, from_name), probar (to) sends a test from the site. |
| `configure_wordpress_site` | write, destructive | General settings: ver, or cambiar with any of blogname, blogdescription, admin_email, timezone_string, date_format, time_format, permalink_structure, show_on_front, page_on_front, page_for_posts, posts_per_page, blog_… |
| `control_wordpress_cache` | write | Clears caches after a change: object cache, transients, rewrite rules and Elementor CSS. |
| `control_wordpress_cron` | write, destructive | WP-Cron events (the platform runs them every 5 minutes): listar, ejecutar (hook), programar (hook, next_run such as now or +1 hour, recurrence hourly/twicedaily/daily), eliminar (hook). |
| `control_wordpress_extensions` | write, destructive | Plugins and themes: listar (with available updates), instalar (slug from wordpress.org or url of a .zip; activate), activar, desactivar (plugins), actualizar (slug or all), eliminar (slug, confirmed), configurar (opti… |
| `create_wordpress_backup` | write | Queues a full backup of the site on its VPS (database plus wp-content, as a .tar.gz outside the public folder). |
| `create_wordpress_staging` | write | Queues a staging copy: a new WordPress site on the same VPS, loaded with a copy of this one and with its own address, to try changes safely. |
| `delete_wordpress_backup` | write, destructive | Deletes one backup file of the site from its VPS. |
| `edit_wordpress_content` | write, destructive | Pages and posts (object page/post): listar (limit, page, status, search), ver (id), crear (content as HTML, fields like post_title, post_status, post_name, meta_input), editar (id, content, fields), duplicar (id; copi… |
| `edit_wordpress_elementor` | write, destructive | Edits the Elementor layout of one page: ver (structure with ids; full for all settings), agregar (element, parent_id, position), modificar (element_id, settings patch: styles, colors, typography, margins, responsive k… |
| `edit_wordpress_elementor_design` | write, destructive | Site-wide Elementor design: listar_plantillas, crear_plantilla (title, template_type such as header, footer, page, section or popup; elements; conditions with Elementor Pro), ver_estilos / cambiar_estilos (settings pa… |
| `edit_wordpress_files` | write, destructive | Files and code of the site, only inside wp-content and never wp-config.php: listar, leer (up to 200 KB), escribir (content; a .php is checked with php -l before replacing), eliminar (confirmed, recursive), ver_codigo_… |
| `edit_wordpress_integrations` | write, destructive | REST integrations: application passwords (listar_claves, crear_clave with user and name, shown once; revocar_clave with user and uuid) and WooCommerce webhooks (listar_webhooks, crear_webhook with fields name, topic, … |
| `edit_wordpress_media` | write, destructive | Media library: listar (limit, page, mime), subir (url that the VPS downloads, or content_base64 and filename up to 6 MB; title, alt, post_id), reemplazar (id and url or content_base64; same attachment, thumbnails rege… |
| `edit_wordpress_menus` | write, destructive | Navigation menus: listar (menus and theme locations), crear (name), eliminar (id), ver_items (id), agregar_item (id plus post_id, term_id with taxonomy, or url with title), quitar_item (item_id), asignar_ubicacion (id… |
| `edit_wordpress_seo` | write, destructive | SEO: ver/editar (post_id, title, description, noindex) through Yoast or Rank Math when active, else the excerpt; ver_sitemap; listar_redirecciones / guardar_redirecciones (redirects: list of {from, to, code}) handled … |
| `edit_wordpress_store` | write, destructive | WooCommerce: products and variations, categories, tags, attributes and their terms, orders, order notes, refunds, customers, coupons, shipping zones with methods and locations, taxes and tax classes, payment gateways … |
| `edit_wordpress_users` | write, destructive | Users, roles and capabilities: listar, crear (login, email, role, send_email), editar (id and wp user update fields such as role or display_name), eliminar (id, reassign, confirmed; company admins only), listar_roles,… |
| `get_wordpress_site` | read | Inspects a WordPress site without changing it: structure, versions, health or a security audit. |
| `get_wordpress_store_reports` | read | WooCommerce reports from the orders of the period (default this month; up to 1000 orders): sales (orders, items, revenue, discounts, shipping and taxes of paid or in-progress orders) or top_sellers (best selling produ… |
| `list_wordpress_backups` | read | Lists the backups of the site, newest first, with file name, size and date. |
| `list_wordpress_sites` | read | Lists the WordPress sites (apps of type wordpress) you can see, with app_id, VPS, address and extras (woocommerce, elementor). |
| `query_wordpress_database` | write, destructive | Queries the site database with wp db query. |
| `read_wordpress_logs` | read | Reads the tail of a log of the site: php (PHP-FPM), wordpress (wp-content/debug.log), nginx_error or nginx_access of its domain. |
| `restore_wordpress_backup` | write, destructive | Queues replacing the site with exactly one source: a backup (roll back), a URL (migrate from anywhere) or another site of the VPS (publish a staging). |
| `run_wordpress_wp_cli` | write, destructive | Runs any wp-cli command on the site as its own user: the universal tool for whatever has no dedicated one (eval, shell and package are refused). |
| `test_wordpress_web` | write | Opens the site in a real headless browser on the VPS, runs the steps (click, fill forms, wait) and returns a screenshot for desktop, tablet or mobile plus the title, the visible text and console errors. |
| `view_wordpress_web` | read | Fetches a page of the site from its own VPS, as a visitor gets it: estado (status, time, size, redirect), html, enlaces (links) or formularios (forms and their fields). |
