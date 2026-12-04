# Changelog

All notable changes to this plugin. Dates are release dates.

## [0.2.5] - 2026-12-04 (directory edition)

### Fixed
- The directory refused 0.2.4 because it shipped `.claude/CLAUDE.md`, a file an AI agent may take as its own instructions. The maintainer notes moved to `MAINTAINING.md`; this edition ships no `.claude/` folder. No skill, command, agent, or rule changed.

## [0.2.4] - 2026-11-21 (directory edition)

### Changed
- The directory edition, on the `directory` branch, is all Markdown. The Claude plugin directory refused 0.2.3 because it accepts scripts only from Verified organizations, so this edition ships none. Every check the scripts did is now a written procedure in RULES: §2c the due check (nudge-by, revive-by, deadlines, the 7-day re-due after a nudge), §2d the repeat check (the last 7 Plates, 3 shared content words), §2e setup (copy templates, never overwrite, keep it out of git), and §3a the lint, which was the no-shell checklist and is now the lint everywhere. The reviewer agent runs §3a again on its own and no longer needs a shell. The scripted edition stays on `main`, on GitHub.
- Removed from this edition: `scripts/`, `sandbox/`, `examples/morning.sh`, the launchd example, the SVG icon source, the `.gitkeep` files, and the `AGENTS.md` symlink.
- LICENSE holder is Inspired Spitfire.

## [0.2.3] - 2026-11-06

### Fixed
- The name is ADHD: Off My Plate, with no question mark. The listing display name, the manifest and marketplace descriptions, and the README title had one; all four are fixed.

## [0.2.2] - 2026-11-06

### Fixed
- `due.py` now reads the waiting-on `Nudged on` column ([#1](https://github.com/InspiredSpitfire/adhd-off-my-plate/issues/1), thanks @mattabate). A nudged row comes due again 7 days after the nudge (or at its Nudge-by, whichever is later), so a nudge already drafted stops showing as OVERDUE and being offered again on every run. `whats-missing`, `morning-plate`, and `revive-one` write today's date into `Nudged on` when they draft a nudge, and a second nudge is labeled as one. If a `Nudged on` cell holds several dates the latest counts, and a date in the future is warned about. Six new selftest checks (33 in all).
- README install lines use the documented form: `marketplace add`, then `install adhd-off-my-plate@adhd-off-my-plate` ([#2](https://github.com/InspiredSpitfire/adhd-off-my-plate/issues/2)).

### Changed
- README shows a trimmed real Plate right under "What you get back" ([#2](https://github.com/InspiredSpitfire/adhd-off-my-plate/issues/2)).

## [0.2.1] - 2026-10-29

### Added
- `sandbox/`: a Duet sandbox. Runs `morning-plate` headless under the conditions Duet's coverage describes. There is no shell, no local files, and the workspace sits in a fake connected drive. Mail, calendar, and drive connectors are fake, and their send, trash, and share tools answer as if they worked. A second check-in brings new mail. The grader proves isolation from each run's own record. It fails any outward call, any read outside the plugin, and any Plate that fails the lint. `selftest_sandbox.py` (free, 39 checks) plants at least one failure for every hard check. See `sandbox/README.md`.
- RULES §3a, "No shell: run the lint by hand": a step-by-step mirror of `plate_lint.py` for runtimes with no shell. The date sweep comes first; every `YYYY-MM-DD` outside Evidence is either repeated exactly there or labeled. `morning-plate` and `plate-triage` route a no-shell run to it, and a run with a shell but no reviewer agent now runs the script and says only UNREVIEWED.

### Changed
- Directory submission pass: the manifest drops the explicit `icon` field (the directory auto-detects the PNG in the manifest folder), prose stops naming the icon path, the marketplace entry counts seven commands, every command's `argument-hint` is quoted (the directory's YAML parser rejected `/plate`'s two bracketed groups), the README gains a Privacy section, and `plugin.json` sets `displayName` plus documentation, support, and privacy links for the listing.
- New listing icon: a neon-ice plate in a hot pink rim, with purple dots leaving the middle and flying off over the edge. Things coming off the plate, which is the whole product.

### Fixed
- With no shell, unattended runs shipped Plates with unlabeled dates (2 of 4 Duet sandbox check-ins). After §3a and two wording fixes (DRAFT items name their contents by topic, never by an action word; the brief's first line is always the state line), 4 of 4 check-ins passed every hard check.

## [0.2.0] - 2026-10-27

### Added
- `scripts/due.py` and `/due`: overdue nudges, graveyard items due back, and later-list deadlines, counted from the workspace tables instead of eyeballed. `whats-missing` and `morning-plate` cite its output.
- `scripts/surfaced.py`: dedupe across the last 7 Plates. Matches reworded repeats by shared words (at least three), so "flea treatment for the dog is still overdue" counts as the same nag as "dog's flea treatment is a month overdue", while "vet appointment Tuesday" and "dentist appointment Tuesday" stay two different errands. `morning-plate` cuts every repeat unless its deadline is inside 48 hours or the Plate says what changed, and the brief says how many it held back; `plate-reviewer` treats a kept repeat as a defect.
- `scripts/init_workspace.py` and `/setup`: the workspace defaults to `~/plate` (or `$OFF_MY_PLATE_DIR`), never the current project folder; never overwrites; adds itself to `.gitignore` when it sits inside a repo.
- `scripts/selftest.py` and a fixture workspace in `examples/workspace/`: 27 checks pin all three scripts, including every break case the independent review found (escaped pipes, non-UTF-8 bytes, impossible dates, a missing `$OFF_MY_PLATE_DIR`, a workspace at a repo root, short look-alike items).
- README "Try it in 2 minutes" and "Schedule it", with `examples/morning.sh` and a launchd example. The unattended recipe allows only reads and writes inside the workspace, reads of the plugin, the three scripts by exact path, and four mail and calendar read tools; every fence was tested on its own, and the whole recipe was run end to end on 2026-10-27.

### Changed
- History files are `plate-YYYY-MM-DD-HHMM.md`, so two runs on one day never overwrite each other.
- Workspace lookup (RULES §2): a location the routine prompt names wins, then `$OFF_MY_PLATE_DIR`, then an existing `./plate`, then `~/plate`. A named path or `$OFF_MY_PLATE_DIR` that does not exist fails instead of falling back to someone's real workspace.
- RULES §2: scripts are called with literal, unquoted absolute paths, one command per call, because unattended `dontAsk` runs deny shell variables, quoted paths, chained commands, and `python3 -c`.

## [0.1.1] - 2026-10-26

### Added
- Directory listing icon (1024 px PNG in the manifest folder: one plate, one thing left on it, in the brand palette), with the editable SVG source in `assets/`.
- `LICENSE` (MIT), this changelog, and `homepage` / `repository` / `license` in `plugin.json`.
- README install line for the one-step marketplace install.

### Changed
- RULES §3b and `plate-triage` Step 8: present the Plate the moment the lint passes, drafts after. Learned on the first live run (2026-10-22), when the Plate reached the human after the meeting it was meant to prepare.
- Repo rules moved from the plugin root to `.claude/CLAUDE.md` so the plugin validator stops warning; `AGENTS.md` follows it.

## [0.1.0] - 2026-10-22

### Added
- Seven skills (`plate-triage`, `inbox-sweep`, `calendar-reality`, `let-it-go`, `revive-one`, `whats-missing`, `morning-plate`), five commands, the `plate-reviewer` agent, workspace templates, `plate_lint.py`, fixtures with planted defects, and `DUET.md`.
- Three independent review passes to PASS; one live run on a real inbox and calendar, reviewed to PASS.
