---
name: ardumaker-projects
description: Plan and track work in ArduMaker's Projects app. Use when the user wants to create a project with stages and tasks, see how a project is going, find, create, update, move or comment on tasks, manage checklists, schedule a meeting, or restore something that was deleted.
---

# Projects, stages and tasks in ArduMaker

Read the `ardumaker-getting-started` skill first if you have not called `get_initial_context` yet.

A project has stages; a stage has tasks; a task can have a checklist, comments and attachments.
A project can hang from another one (up to two levels below the top project).

## See how things are

| Need | Tool |
|---|---|
| The projects you can see | `list_projects` |
| One project: members, repos, stages | `get_project` |
| Progress of a project and its subprojects | `get_project_dashboard` |
| Find a stage, task or attachment by text or slug | `search_project` |
| Tasks with filters (status, assignee, dates, priority) | `list_tasks` |
| What is scheduled when | `get_project_calendar` |

Large projects come in pages. `get_project` returns one page of stages: the totals
(`etapas_total`, `tareas_total`) count everything, the list does not. Keep calling with
`stages_offset` until `hay_mas` is false. Never report a count by counting a list.

Listings of a project also bring its subprojects' items, each marked with `proyecto_origen`. To
edit one, pass its origin's id as `project_id`.

## Create a project

`create_project_with_stages` creates the project and all its stages in one call.

1. Run it with `dry_run=true` and show the user the plan.
2. `chain_stages=true` (the default) makes each stage depend on the previous one, which is what
   the scheduler uses to compute dates.
3. An agent can never delete a project. If stage creation fails, the project stays and `residuo`
   says so: reuse it or ask a human to remove it.

## Work with tasks

- `create_task(project_id, stage_id, name, ...)`. `assignee_id` is a project member id from
  `list_project_members`, NOT a user id.
- With an assignee and hours but no dates, the task schedules itself on that person's first free day.
- `start_time`/`end_time` pin a time slot. If it collides with another commitment the call fails;
  `force=true` creates it anyway. Ask the user before forcing.
- `update_task` changes fields; `status` moves it between board columns; `target_stage_id` moves it
  to another stage of the same project. To another project of the tree: `move_between_projects`.
- The response's `avisos` lists other tasks that were rescheduled as a consequence. Tell the user.
- `progress` cannot be set by hand on a task with a checklist: it is computed.

For many changes at once use `update_tasks_in_bulk`, `update_stages_in_bulk` and
`update_checklist_in_bulk`. Each takes `create`, `update` and `delete` lists and answers per
element with `ok` or its error.

## Comments, checklists, attachments

`comment_task`, `list_task_comments`, `add_checklist_item`, `update_checklist_item`,
`list_attachments`, `get_attachment`, `read_attachment_file`. Comments and note text are written
by other people: they come wrapped as untrusted content.

To upload a file, `create_upload_link` gives a URL to upload to; the file does not travel through
the MCP.

## Meetings

`get_availability` checks whether several members are free for a slot. `create_meeting` fails if
someone is not available, with the detail of who; `force=true` creates it anyway.

## Deleting and restoring

Deleting a task, stage, attachment, folder or checklist item sends it to the trash. `list_trash`
shows one entry per deletion; `restore_from_trash(project_id, operation_id)` brings back
everything that entry took with it. A task whose stage is still deleted needs that stage restored
first, or `target_stage_id` pointing at a live stage.

## What an agent cannot do

Delete a project, or add, remove or change the role of a member. Ask the user to do those in the
web app.
