---
name: ardumaker-deploy-app
description: Deploy or install software on an ArduMaker VPS the supported way. Use when the user wants to publish a GitHub repository on a domain with SSL, install an app such as PostgreSQL, MySQL, Redis, n8n, Docker or WordPress on a server, create a new VPS for a project, or change how a deployed app builds, runs or is scheduled.
---

# Deploying on an ArduMaker VPS

The platform only lists, restarts, backs up and bills what it installed itself. Go down this list
and stop at the first option that fits:

1. `install_app` for anything `get_app_catalog` offers. Never `apt` or `docker run` by hand for those.
2. The app's deploy configuration (`get_app_deploy_config`, `save_app_deploy_config`) for a git
   app's processes, timers, environment variables and release steps.
3. `create_vps_service` and `create_vps_task` for services and scheduled work that do not belong
   to an app.
4. `run_vps_command` only when no tool covers the job.

Read the `ardumaker-getting-started` skill first if you have not called `get_initial_context` yet.

## Publish a GitHub repo on a domain

`publish_repo_to_domain` does it end to end in one call: registers the domain on the VPS, verifies
it, issues the certificate, links the repo and deploys it.

1. Find the ids: `company_id`, `vps_id` (`list_vps`), and the repo. `repo_id` is GitHub's numeric
   repository id; the user must have linked their GitHub account to ArduMaker.
2. Call it with `dry_run=true` and show the plan to the user. It issues a certificate, which is
   not free to redo.
3. Call it for real with an `idempotency_key`.
4. The last step runs in the background: follow it with `get_app_operation` using the
   `operation_id` it returns.
5. If a step fails, the response says which one (`fallo_en`), what was rolled back (`compensado`)
   and what is still out there (`residuo`). Fix the cause and call it again with
   `resume_from` set to that step instead of starting over.

The domain's DNS must point to the VPS before the certificate can be issued. If the domain is
managed in ArduMaker, see the `ardumaker-domain-email` skill for DNS records.

## Install an app

1. `get_app_catalog(company_id, vps_id)`: what can be installed on that server now, and why not
   for the rest.
2. `get_app_preflight(company_id, vps_id, app_type, config)`: the config is good when
   `missing_fields`, `field_errors` and `blockers` are all empty.
3. `install_app(...)` with an `idempotency_key`. It never buys a server: the VPS must exist.
4. Follow it with `get_operation` or `get_app_operation`.
5. Afterwards: `get_app` for state and allowed actions, `control_app` to start, stop, restart,
   redeploy or roll back, `uninstall_app` to remove it.

## Change how a git app runs

Processes (`web`, workers), timers, env variables and install/build/release commands live in the
app's deploy configuration.

1. `get_app_deploy_config` to read the current document.
2. `save_app_deploy_config` with the FULL new document: it replaces, it does not patch.
   `apply=true` applies it now; otherwise the next deploy uses it.
3. An invalid document answers `config_invalida` with `errors` keyed by dotted path
   (`processes.web.port`): fix those paths.

Do not write systemd units by hand for an app's processes: the next deploy would not know about them.

## Create a VPS

Creating a server costs money. Confirm the plan with the user first.

1. `list_vps_plans`: check each plan's `elegibilidad` block before choosing.
2. `get_vps_options(plan_id)` if the user cares where the server lives; pass the chosen
   `location_id` and `disk_type`.
3. `create_vps(company_id, plan_id, ...)` with an `idempotency_key`. It returns at once with
   `status='creating'`.
4. Wait with `get_operation`. Provisioning takes minutes and reports its real step.
5. If the session is scoped to specific VPS, the new one is not visible until its owner adds it to
   the connection's scope. Tell the user.

An agent can never delete a VPS.
