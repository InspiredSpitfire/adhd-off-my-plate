---
name: setup
description: Create your Off My Plate workspace (default ~/plate, never inside a project repo) and answer the three questions that size every Plate.
argument-hint: '[optional workspace path]'
---

Set up the Off My Plate workspace.

1. Load the `plate-triage` skill only to learn where the plugin lives: its base directory is shown when it loads, and the plugin root is two levels above it. Do not follow that skill's steps, including its line about running `/setup` when no workspace exists; this is `/setup`. Read `RULES.md` at the plugin root, then do only RULES §2e, with the path typed after the command if one was given. Do not build a Plate. It creates the workspace at `~/plate` unless a path or the `OFF_MY_PLATE_DIR` environment variable says otherwise, never overwrites an existing file, and keeps the folder out of git. Show what it created and kept.
2. If the workspace is new, or `config.md` still has blank ★ lines, ask the three ★ questions in ONE message: waking window and real work hours on a good and a bad day; life anchors with rough times; the buckets the work is for. Offer to skip any of them; a skipped answer becomes a labeled ASSUMED default.
3. Write the answers into `config.md` (show the change first). Fill nothing the human did not say.
4. End with one line: the next command to run, which is `/plate`.

Ask nothing else. Do not read mail or calendar here.
