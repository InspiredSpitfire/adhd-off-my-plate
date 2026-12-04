# Maintaining ADHD: Off My Plate (directory edition)

Notes for whoever maintains this branch. Not part of what the plugin does.

A chief of staff for one ADHD brain. Product name: **ADHD: Off My Plate** (named by Inspired Spitfire 2026-10-22; no question mark, anywhere). Slug: `adhd-off-my-plate`. Status: v0.2.5 (2026-12-04), directory edition (branch `directory`). Public at github.com/InspiredSpitfire/adhd-off-my-plate since 2026-10-22 (pushed on the owner's explicit go). First live run on the owner's real inbox and calendar 2026-10-22, reviewed to PASS. Submitted to the Claude plugin directory 2026-10-29 (in review). Built as the demo for the owner's Claude Duet application: the `morning-plate` skill is the routine Duet would run each morning on its own cloud machine.

## Layout
- `RULES.md` — the shared rulebook every skill reads: workspace, the Plate format, approval gates, evidence labels, brain-state sizing, the graveyard. Change rules here, not in seven places.
- `skills/` — seven skills. `plate-triage` is the product; the other six are its organs and also run alone.
- `agents/plate-reviewer.md` — independent PASS / NEEDS REVISION reviewer. Runs the RULES §3a lint itself and judges the Plate against the workspace.
- `commands/` — `/setup`, `/plate`, `/morning`, `/due`, `/let-go`, `/revive`, `/missing`.
- `templates/` — blank workspace files copied on first run.
- `examples/` — a sample brain dump, a passing Plate, a Plate with planted defects (the lint must keep catching them), and `workspace/`, a fixture workspace.
- No scripts. The Claude plugin directory refuses scripts and other code from publishers that are not a Verified organization, so this branch is all Markdown, JSON, and the PNG icon. Every counted check is a written procedure in RULES (§2c due, §2d repeats, §2e setup, §3a lint).
- `DUET.md` — how this runs inside Claude Duet, with every Duet fact labeled by source.

## Rules
- The Plate has exactly one next step. Not a menu. The lint enforces it; do not soften the lint.
- Nothing is sent, paid, booked, cancelled, or deleted by this plugin. Every "off my plate" item carries a gate: `AUTO` (reading, sorting, filing, writing into the workspace), `DRAFT` (text only; the human sends), `NEEDS YOUR GO` (anything that leaves the building). The lint fails outward verbs at AUTO or DRAFT by heuristic; the reviewer agent reads the rest.
- Letting go is a move to the graveyard with a revive-by date or `never`. It is not deletion. Revival rights are the whole reason an ADHD brain can let go.
- The Brain-State System (Feral, Froggy, Foggy, Fried) is Inspired Spitfire's framework: four states, never renamed, definitions in RULES §5 and authoritative in `she-rebels-brand-kit`. Skill internals stay plain so any user can run them in their own voice.
- Never invent a deadline, a sender, a commitment, or a calendar event. Everything in a Plate is EVIDENCE (quoted), INFERENCE (reasoned, stated), or ASSUMED (a guess the human can correct).
- No medical or diagnostic claims anywhere. Brain states are a way to size a day, not treatment.
- Two editions. `main` is the scripted edition (scripts, sandbox, scheduler examples), installed from GitHub. `directory` is this Markdown-only edition, submitted to the directory. A fix to a skill, command, agent, template, or RULES lands on `main` first and is then carried to `directory` by hand, with every script call rewritten to its RULES procedure. Never merge `main` into `directory` wholesale: it would bring the scripts back.
- Allowed here: Markdown, text, JSON, YAML, and PNG/JPEG/GIF/WebP/ICO images. No file may start with `#!`. No `.svg`, no symlinks, no `.gitkeep`, no package files, no hooks, and no agent-instruction files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, `.cursorrules`, anything under `.claude/`).
- After any change run `claude plugin validate . --strict --profile directory` and check the allowed-files rule: `git ls-files | grep -v -E '\.(md|txt|json|ya?ml|png|jpe?g|gif|webp|ico)$'` must print only `.gitignore` and `LICENSE`.
- Publishing, pushing to a public repo, submitting to a marketplace, or listing for sale is an outward action: needs the owner's explicit go.
- On `main`, these rules live in `.claude/CLAUDE.md` (plugin validator warns on a root CLAUDE.md) and `AGENTS.md` symlinks to it. Here they live in `MAINTAINING.md`: the directory refuses any file an AI agent may take as its own instructions (it refused 0.2.4 for `.claude/CLAUDE.md`), so this branch ships no `CLAUDE.md`, no `AGENTS.md`, and no `.claude/` folder. The listing icon is the PNG in the manifest folder, auto-detected by the directory (no `icon` field: a manifest or prose naming the image path triggers a directory policy hold); its editable SVG source lives on `main` in `assets/` (an SVG other than the icon is refused here). The directory keeps the first submitted icon permanently.
- README, DUET.md pitch copy, and launch posts are Inspired Spitfire territory: load `she-rebels-brand-kit` before editing them. Public author name is "Inspired Spitfire", never a legal name.
