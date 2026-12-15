---
name: due
description: What's due. Overdue nudges, graveyard items due back, and deadlines from your later list, counted step by step, not guessed.
argument-hint: '[days ahead, default 3]'
---

Days ahead: the number typed after the command, otherwise 3. Load the `whats-missing` skill only to learn where the plugin lives: its base directory is shown when it loads, and the plugin root is two levels above it. Do not follow that skill's steps or its own window. Read `RULES.md` at the plugin root, then run only the due check, RULES §2c, on the workspace (RULES §2 lookup) with the days ahead given here. Show its result lines and any warnings.

Then one line: the single overdue item most likely to cost something this week, and its handling (a DRAFT nudge, a Keep, or a revive-by moved on the human's word). If nothing is due, say so in one line and stop.
