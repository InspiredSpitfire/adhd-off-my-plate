# ADHD: Off My Plate (Claude Code plugin)

A chief of staff for one ADHD brain. Product name: **ADHD: Off My Plate** (named by Inspired Spitfire 2026-10-22; no question mark, anywhere). Slug: `adhd-off-my-plate`. Status: v0.3.0 (2026-11-16, pushed to public main 2026-11-24) adds straight talk. Public at github.com/InspiredSpitfire/adhd-off-my-plate since 2026-10-22 (pushed on the owner's explicit go). First live run on the owner's real inbox and calendar 2026-10-22, reviewed to PASS. Submitted to the Claude plugin directory 2026-10-29 (in review). Built as the demo for the owner's Claude Duet application: the `morning-plate` skill is the routine Duet would run each morning on its own cloud machine.

## Layout
- `RULES.md` — the shared rulebook every skill reads: workspace, the Plate format, approval gates, evidence labels, brain-state sizing, the graveyard. Change rules here, not in seven places.
- `skills/` — eight skills. `plate-triage` is the product; six are its organs and also run alone. `straight-talk` is the session-wide reply mode (answer first, one next step last); it never reshapes a Plate (RULES §11).
- `hooks/` — `hooks.json` and `always_on.py`: a SessionStart hook that prints the straight-talk rules only when the opt-in flag file exists (`/straight always`, `scripts/straight_talk.py`). It must never block a session: every failure exits 0. Straight talk is adapted from ayghri/i-have-adhd (MIT, notice in `THIRD-PARTY.md`): say "adapted from", never "written new".
- `evals/` — straight talk's with-vs-without eval: `cases.jsonl`, `rubric.md` (the judge block must never name a condition). `scripts/straight_eval.py run --go` spends real usage (never run yet; isolation unconfirmed); `scripts/selftest_straight.py` is free and pins the hook, the toggle, the harness, and the other-agent copies.
- Codex, ChatGPT, Dots — `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json`. Codex install tested 2026-12-08. A Dot has no installer: it uses account plugins, so the Dot route is the ZIP from `python3 scripts/build_openai_plugin.py build` (directory submission or workspace upload, both the owner's go). Run its `check` after any manifest or skill frontmatter edit; add new shipped files to `SHIP_FILES`.
- Other agents — `.codex-plugin/`, `.agents/plugins/`, `.cursor/skills/straight-talk/` (a byte-for-byte copy of the skill, re-copy after every edit), `gemini-extension.json` + `GEMINI.md`, `qwen-extension.json`, `kimi.plugin.json`. All untested on their runtimes (INSTALL.md says so); versions must match `plugin.json`.
- `agents/plate-reviewer.md` — independent PASS / NEEDS REVISION reviewer. Runs `scripts/plate_lint.py` and judges the Plate against the workspace.
- `commands/` — `/setup`, `/plate`, `/morning`, `/due`, `/let-go`, `/revive`, `/missing`, `/straight`.
- `templates/` — blank workspace files copied on first run.
- `examples/` — a sample brain dump, a passing Plate, a Plate with planted defects (the lint must keep catching them), `workspace/` (the fixture the script self-test pins), and the scheduling examples `morning.sh` and the launchd plist.
- `scripts/check_plugin.py` — component reachability check. `scripts/plate_lint.py` — structural check of a Plate. `due.py`, `surfaced.py`, `init_workspace.py` (shared helper `_ws.py`) — see RULES §2b; `selftest.py` pins them.
- `DUET.md` — how this runs inside Claude Duet, with every Duet fact labeled by source.
- `sandbox/` — the Duet sandbox: fake mail, calendar, and drive connectors, a headless runner, and a grader. `python3 sandbox/selftest_sandbox.py` is free; `python3 sandbox/duet_sandbox.py` spends real usage. Runs get a plugin copy without `sandbox/` so fixtures and the answer key stay unreadable.

## Rules
- The Plate has exactly one next step. Not a menu. The lint enforces it; do not soften the lint.
- Nothing is sent, paid, booked, cancelled, or deleted by this plugin. Every "off my plate" item carries a gate: `AUTO` (reading, sorting, filing, writing into the workspace), `DRAFT` (text only; the human sends), `NEEDS YOUR GO` (anything that leaves the building). The lint fails outward verbs at AUTO or DRAFT by heuristic; the reviewer agent reads the rest.
- Letting go is a move to the graveyard with a revive-by date or `never`. It is not deletion. Revival rights are the whole reason an ADHD brain can let go.
- The Brain-State System (Feral, Froggy, Foggy, Fried) is Inspired Spitfire's framework: four states, never renamed, definitions in RULES §5 and authoritative in `she-rebels-brand-kit`. Skill internals stay plain so any user can run them in their own voice.
- Never invent a deadline, a sender, a commitment, or a calendar event. Everything in a Plate is EVIDENCE (quoted), INFERENCE (reasoned, stated), or ASSUMED (a guess the human can correct).
- No medical or diagnostic claims anywhere. Brain states are a way to size a day, not treatment.
- After any change run `python3 scripts/check_plugin.py && claude plugin validate . --strict --profile directory` and the commands in README "Verify" (two lint runs, `selftest.py`, and `selftest_straight.py`).
- Publishing, pushing to a public repo, submitting to a marketplace, or listing for sale is an outward action: needs the owner's explicit go.
- Rules live in `.claude/CLAUDE.md` (plugin validator warns on a root CLAUDE.md); `AGENTS.md` symlinks to it. The listing icon is the PNG in the manifest folder, auto-detected by the directory (no `icon` field: a manifest or prose naming the image path triggers a directory policy hold); its editable source is the SVG in `assets/` (render with QuickLook: `qlmanage -t -s 1024`, rename the output). The directory keeps the first submitted icon permanently.
- README, DUET.md pitch copy, and launch posts are Inspired Spitfire territory: load `she-rebels-brand-kit` before editing them. Public author name is "Inspired Spitfire", never a legal name.
