# Changelog

All notable changes to this plugin, directory edition. Dates are release dates. The scripted edition keeps its own, fuller changelog on GitHub.

## [0.2.7] - 2026-12-16 (directory edition)

### Fixed
- The directory flagged wording in the overview page and this changelog. Both are reworded. No skill, command, agent, or rule changed.

## [0.2.6] - 2026-12-15 (directory edition)

### Fixed
- The directory refused 0.2.5 for text that reads like commands, variables, or web addresses. This release rewords it. Commands say "whatever was typed after the command" where they used a placeholder. Skills find the rulebook by its place in the plugin folder. The workspace environment variable is named in plain words. The workspace rule describes the git check in words. Web addresses are gone from the Duet notes and the examples. The overview page links to the scripted edition on GitHub for its timed-run features.
- The maintainer notes and the review history no longer ship in this edition. The review history stays with the scripted edition on GitHub.
- `/setup` and `/due` load a skill first so they can find the rulebook, and the skills tell the reviewer where the plugin lives. A command and an agent are not shown their own folder; a skill is.
- No rule, gate, or Plate format changed. Earlier entries below are condensed from this edition's earlier changelog.

## [0.2.5] - 2026-12-04 (directory edition)

### Fixed
- The directory refused 0.2.4 because it shipped a file an AI agent may take as its own instructions. That file is gone from this edition. No skill, command, agent, or rule changed.

## [0.2.4] - 2026-11-21 (directory edition)

### Changed
- The directory edition is all Markdown. The Claude plugin directory accepts scripts only from Verified organizations, so this edition ships none. Every check the scripts did is now a written procedure in RULES: §2c the due check, §2d the repeat check, §2e the workspace procedure, and §3a the lint. The reviewer agent runs §3a again on its own.
- Removed from this edition: the scripts, the Duet sandbox, the timed-run examples, and the icon's editable source.
- The license holder is Inspired Spitfire.

## [0.2.3] - 2026-11-06

### Fixed
- The name is ADHD: Off My Plate, with no question mark, everywhere.

## [0.2.2] - 2026-11-06

### Fixed
- A nudge already drafted stops showing as overdue on every run. A nudged row comes due again 7 days after the nudge, or at its nudge-by date, whichever is later (issue 1, thanks to GitHub user mattabate).

### Changed
- The overview shows a trimmed real Plate right under "What you get back" (issue 2).

## [0.2.1] - 2026-10-29

### Added
- RULES §3a, the lint as a by-hand checklist, date sweep first.
- A Privacy section on the overview page, and a new listing icon: a plate with things flying off the edge.

### Fixed
- With no shell, 2 of 4 unattended test check-ins shipped a Plate with an unlabeled date. After §3a and two wording fixes, 4 of 4 test check-ins passed every hard check.

## [0.2.0] - 2026-10-27

### Added
- `/due`: overdue nudges, graveyard items due back, and later-list deadlines, counted from the workspace tables.
- The repeat check across the last 7 Plates, so the morning brief stops nagging about what it already said.
- `/setup`: the workspace defaults to a plate folder in your home folder, never the current project folder, and never overwrites.
- "Try it in 2 minutes" and "Schedule it" guides.

### Changed
- History files carry the time as well as the date, so two runs on one day never overwrite each other.

## [0.1.1] - 2026-10-26

### Changed
- Present the Plate the moment the lint passes, drafts after. Learned on the first live run, when the Plate reached the human after the meeting it was meant to prepare.

## [0.1.0] - 2026-10-22

### Added
- Seven skills, the first commands, the `plate-reviewer` agent, workspace templates, examples with planted defects, and the Duet notes.
- Three independent review passes to PASS; one live run on a real inbox and calendar, reviewed to PASS.
