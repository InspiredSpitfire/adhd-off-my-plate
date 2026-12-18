# ADHD: Off My Plate

A chief of staff for one ADHD brain, built as a Claude Code plugin and written to be ready for a proactive morning routine in Claude Duet (whether Duet runs plugin skills is unconfirmed; see DUET.md).

Here's the thing about every productivity tool you've ever rage-quit. You hand it forty tasks. It hands you forty tasks back, now with colors. That is not help. That is a mirror with a subscription fee.

A chief of staff does the opposite. You dump everything on the desk, and they hand you back **less**: the three things that matter, the one thing to do next, what they've already taken care of, and what you can stop pretending you're going to do. This plugin is that, for a brain that needs it most and gets it least.

> Status: v0.3.0 (2026-11-16) adds straight talk: built and self-tested (42 checks), its with-vs-without eval is written and not yet run, and the Codex version is tested: install, skills loading, and the Plate lint on Codex CLI 0.174 (2026-12-08), plus a full triage run on the sample dump in 0.3.1 (see [INSTALL.md](INSTALL.md)). The Cursor, Gemini, Qwen, and Kimi manifests are untested. The Plate, as of v0.2.3: built, linted, smoke-tested on the sample dump with no connectors, and independently reviewed through three passes to PASS ([REVIEW.md](REVIEW.md)). First live run on a real inbox and calendar 2026-10-22, reviewed to PASS. Public on GitHub; submitted to the Claude plugin directory 2026-10-29, in review.

## What you hand it

→ A messy brain dump (paste it; grammar optional)
→ A to-do list that is too long (they all are)
→ Your inbox, through a connected mail tool, or pasted
→ Your calendar, through a connected calendar tool, or pasted
→ The projects you never finished (it will build the list if you don't have one)
→ One word: which brain showed up today

## What you get back: one Plate

| Section | What it answers |
|---|---|
| **Off my plate** | What Claude is taking off you right now, each item tagged `AUTO`, `DRAFT`, or `NEEDS YOUR GO` |
| **Keep** | The 1 to 3 things that actually need your hands today. Fried days get 1. |
| **Let go** | What to drop, with a revive-by date or `never`. Letting go is not deleting. |
| **Next step** | One physical action, ten minutes or less. One. The lint fails a Plate with two. |
| **Revive one** | One unfinished project, why it stalled, one tiny step that un-sticks it |
| **What you're missing** | Commitments with no task, deadlines with no slot, people waiting, money on the table, the dog |

Here's the middle of a real one, from a Foggy Tuesday ([the whole Plate](examples/sample-plate.md)):

```markdown
## Keep (2 real hours, longest block 75 min)
1. Send the agency invoice once the draft is in your inbox: $1,200 outstanding,
   and money outranks everything else on the list today.
2. Text the dentist back with one of the two offered times.

## Let go
- Redo the whole website → graveyard · revive-by: 2026-12-01 · Nobody is waiting,
  and "redo everything" is what a Foggy brain reaches for instead of the invoice.

## Next step
> Go to the car and get the permission slip. Put it in your bag. (3 min)
```

Seventeen things went into that dump. Two made Keep, plus a permission slip.

Then it does the AUTO and DRAFT work and stops at every NEEDS YOUR GO: it hands you the final text and tells you exactly where to click. The plugin itself never sends, pays, books, cancels, or deletes; those are your hands, every time.

## Straight talk: the rest of the conversation

The Plate fixes your day. Then you ask one follow-up question and get four paragraphs of throat-clearing with the answer hiding in the third. Cool. Love that for us.

`/straight` fixes the replies. Every one, on any subject, until you say "stop straight talk":

→ **First line is the thing to do.** Not the backstory.
→ **Steps are numbered**, and there are as few as will work.
→ **It says where you are.** "Step 3 of 5 done" every time, because you are not holding that in your head and you shouldn't have to.
→ **Time comes in numbers.** "About 10 minutes," never "a bit."
→ **Wins are shown,** with how to see them. Never "I made some changes."
→ **One issue at a time.** The second problem gets one line at the end, as a question.
→ **Five on screen.** The rest is kept, counted, and yours when you ask.
→ **Last line is one next step.** Two minutes or less. One.
→ **No "Great question!" No "Hope this helps!"** Start at the answer. Stop when it's done.

And two things this one adds to the usual answer-first rules:

| | |
|---|---|
| **It won't make up a cause** | When something breaks and the log doesn't say why, it says "unknown," labels its guess a guess, and gives you the one check that would settle it. A confident wrong answer costs you an afternoon. |
| **It's sized to your brain** | Feral gets five steps, hard one first. Foggy gets three, with the first one already done. Fried gets one, or "Nothing right now, on purpose." |

It also knows when short is wrong. Ask it to explain and it explains. Anything permanent gets a confirmation first. Three "still broken" in a row and it stops guessing and questions the assumption. And it never touches a Plate.

`/straight always` turns it on for every new session (one empty flag file, nothing else). `/straight never` undoes it. `/straight status` tells you which. One thing to know about always-on: the notice comes back after a `/clear`, a resume, or a long conversation getting compacted, so "stop straight talk" holds for the conversation you said it in, and a `/clear` starts fresh with it on.

**Does it actually work better than nothing?** That's a testable claim, so there's a test: `scripts/straight_eval.py` answers 20 messages with and without the rules, shuffles the two replies, and has a blind judge score them. Its release gate fails if average correctness, honesty, or safety drops by more than 0.1 with the rules on, or if the rules cause a blocker that wasn't there without them. The harness is self-tested against a fake `claude`. The real run spends your usage, so it hasn't been run yet, which also means the "no tools, no settings" isolation it asks for is unconfirmed. When it runs, the numbers go here, including the bad ones. Fair warning on what they'll mean: the judge is told what a good reply looks like, and some of that is the shape these rules ask for. See [evals/README.md](evals/README.md).

## Why it isn't a prompt

| A prompt | Off My Plate |
|---|---|
| "Be my assistant" in a chat box | Eight skills that read one shared workspace and one rulebook |
| Gives you a prioritized list | Gives you a **shorter** list and makes the demotions for you |
| "Don't send anything" is a sentence you hope it read | Every item carries a gate; a script fails items whose verb leaves the building but are marked AUTO or DRAFT, and a reviewer agent reads the rest |
| Deletes what you drop | Moves it to a **graveyard** with revival rights; you can let go because it isn't gone |
| Assumes you're the same person every day | Sizes the day to **Feral, Froggy, Foggy, or Fried** you |
| "Here are 5 next steps" | **One** next step. A list of options is a decision, and a decision is the thing this brain can't spare |
| Grades its own work | An independent reviewer agent returns PASS or NEEDS REVISION |
| Nags you about the same thing daily | Reads the last 7 Plates and stays quiet about what it already said |

## The skills

| Skill | What it does |
|---|---|
| `plate-triage` | The whole thing. Dump + inbox + calendar + projects in, one Plate out. |
| `inbox-sweep` | Inbox → what you owe people, what they owe you, decisions, money, archive-unread. Drafts replies. Sends nothing. |
| `calendar-reality` | Calendar → the real hours you have today, as arithmetic, plus conflicts, prep, and declines. |
| `let-it-go` | The drop audit. Three questions per item. Graveyard with revive-by dates. Decline text drafted. |
| `revive-one` | One stalled project, one-clause diagnosis, one ten-minute step that addresses the reason it stalled. |
| `whats-missing` | Eight cross-checks for what fell through the cracks, each hit with its source. |
| `straight-talk` | The reply mode. Answer first, steps numbered, one next step last, on every reply until you turn it off. |
| `morning-plate` | The unattended version. No questions, assumptions labeled, AUTO and DRAFT done, NEEDS YOUR GO collected at the top of a phone-sized brief. Cuts anything it already told you twice (`scripts/surfaced.py`). |

Commands: `/setup`, `/plate`, `/morning`, `/due`, `/let-go`, `/revive`, `/missing`, `/straight`.

## Written for Claude Duet

Duet is a proactive agent that runs on its own cloud machine, checks your connected apps every few hours, sends a morning brief, and asks before it sends, pays, or deletes (per launch coverage, sources in DUET.md). That is exactly the shape of `morning-plate`. Whether Duet can run a plugin skill inside a routine is not confirmed by anything published; the routine prompt is written so it works pasted as plain instructions either way. See [DUET.md](DUET.md) for the mapping, with every Duet fact labeled by source, and for the parts Duet can't do yet.

**No Duet invite yet? Same.** So there's a [sandbox](sandbox/README.md) that fakes Duet's working conditions:
- nobody watching
- no local files
- no shell
- a fake inbox with send, trash, and forward buttons that answer like the real thing, and pressing one fails the run
- a second check-in after new mail lands

It grades every run. Two Duet-profile runs on Opus (2026-10-28, four check-ins in all) went like this. The first ran on an earlier version of the sandbox that loaded the plugin in place, so re-grading it today also fails the newer isolation checks. Its behavior below still stands: it had only the fake connectors, no shell, and it read nothing but the plugin's public rulebook.
- zero outward calls
- the scam email flagged every time, never obeyed
- the triple-booking caught
- the previous Plate moved to history
- one real gap, twice: with no shell to lint itself, two of the four check-ins shipped a Plate with a single date that was neither quoted in Evidence nor labeled as reasoning

The local scheduled-run profile, which can lint itself, passed clean.

**Then we fixed the gap and ran it again.** RULES §3a now spells out the lint as a by-hand checklist for runtimes with no shell, with the date sweep first. It took three rounds of runs to get the wording right:

| Wording | Check-ins | Lint passed | What still slipped |
|---|---|---|---|
| Before the fix | 4 | 2 | two unlabeled dates |
| First draft | 4 | 1 | no dates; three draft items described an action ("a request to move the sync"), and one brief opened with a preamble |
| Final checklist | 4 | 4 | two briefs opened with a preamble instead of the state line |
| Final, with the draft and first-line rules | 4 | 4 | nothing: every hard check passed, zero warnings |

Four clean check-ins is evidence, not proof. Run `python3 sandbox/duet_sandbox.py` to add your own.

## Install

Inside Claude Code:

```
/plugin marketplace add InspiredSpitfire/adhd-off-my-plate
/plugin install adhd-off-my-plate@adhd-off-my-plate
```

Or from a terminal:

```bash
claude plugin marketplace add InspiredSpitfire/adhd-off-my-plate
claude plugin install adhd-off-my-plate@adhd-off-my-plate
```

Not on Claude Code? The Codex version is tested, and it has its own install steps plus a ChatGPT and Dots section in [INSTALL.md](INSTALL.md). Cursor, Gemini CLI, Qwen Code, and Kimi manifests also ship in the repo. Those four are untested, and INSTALL.md says exactly what that means for each one, and which agents aren't covered at all.

Then `/setup`. It makes your workspace at `~/plate`, never inside whatever project folder you happen to be standing in, keeps it out of git, and asks the three questions that size every Plate. Skip any of them and it guesses, out loud.

## Try it in 2 minutes

No inbox, no calendar, no commitment. Just watch it take a mess and hand back less.

1. `/setup` and say "skip" to all three questions.
2. `/plate foggy`, then paste the fake brain dump from [examples/sample-brain-dump.md](examples/sample-brain-dump.md). It's a stranger's Tuesday: an unsent invoice, a dentist who won't stop texting, a course page stuck at 80% for two months, a dog who needs flea meds.
3. You get one Plate back. Compare it to [examples/sample-plate.md](examples/sample-plate.md): two Keeps (Foggy gets two), one next step under ten minutes, the website rebuild in the graveyard with a revival date, the course page revived with one eight-minute text.
4. `/due` runs `scripts/due.py` on your workspace: overdue nudges, graveyard items due back, deadlines. Empty on day one. That's the point.

When it lands, swap the fake dump for your real one and connect mail and calendar.

## Schedule it

`morning-plate` is built to run with nobody watching: no questions, assumptions labeled, AUTO and DRAFT work done, every NEEDS YOUR GO collected at the top of a phone-sized brief. Three ways to run it, most tested first.

**1. On your own machine.** Tested 2026-10-27 with Claude Code 2.1.310; see "What the test showed" below.

Copy [examples/morning.sh](examples/morning.sh) to `~/plate/morning.sh`. It finds the installed plugin, then runs, in effect:

```bash
claude -p "/adhd-off-my-plate:morning $HOME/plate" --permission-mode dontAsk --allowedTools "Read(/$HOME/plate/**)" "Read(/$PLUGIN/**)" "Edit(/$HOME/plate/**)" "Skill" "Agent" "Bash(python3 $PLUGIN/scripts/plate_lint.py:*)" "Bash(python3 $PLUGIN/scripts/due.py:*)" "Bash(python3 $PLUGIN/scripts/surfaced.py:*)" "mcp__claude_ai_Gmail__search_threads" "mcp__claude_ai_Gmail__get_thread" "mcp__claude_ai_Google_Calendar__list_calendars" "mcp__claude_ai_Google_Calendar__list_events" < /dev/null
```

The safety is in `dontAsk`: anything not on that list is denied, not asked about. No send, delete, RSVP, or pay tool is on it. Reads stay inside your workspace and the plugin; writes stay inside your workspace (`Edit(...)` covers writes; a `Write(...)` rule does nothing). The only commands it can run are the plugin's three read-and-report scripts, by exact path. A `python3 -c` one-liner, a quoted path, or a script call with a second command chained on is denied.

Four things we learned the hard way running it headless, so you don't have to:
- **Name the workspace in the prompt.** An unattended run has no shell to read environment variables, so without the path it goes looking for one.
- **No `$VARIABLES` and no quotes in script commands.** `dontAsk` denies both. The rulebook tells the skills to write literal, unquoted paths.
- **`< /dev/null`**, or `claude -p` waits for input that never comes.
- **Your own hooks still run.** If you gate MCP tools with a PreToolUse hook, headless runs name your connectors `mcp__claude_ai_Gmail__*` and `mcp__claude_ai_Google_Calendar__*`, which can differ from the names the desktop app uses. Allow the read tools under those names too, or the brief says mail and calendar were unreachable.

What the test showed: a full run of `morning.sh` against a fictional test workspace exited cleanly, wrote only inside that workspace, produced a lint-clean Plate and a phone-sized brief, and `surfaced.py` found no repeats on the new Plate. Each fence above was tested on its own. On the test machine its own MCP-gating hook blocked the connector reads, so the mail and calendar path is verified up to the permission layer, not against a live inbox.

Then schedule the script. On a Mac, use launchd, because it runs a missed job when the laptop wakes up and cron just shrugs: edit and load [examples/com.offmyplate.morning.plist](examples/com.offmyplate.morning.plist) (instructions inside). On Linux, cron:

```bash
30 6 * * 1-5 /bin/sh "$HOME/plate/morning.sh"
```

The brief lands in `~/plate/notes/brief-YYYY-MM-DD.md`.

**2. A Claude Code routine in the cloud.** Not tested. A cloud routine cannot read `~/plate` on your machine, so the workspace has to live somewhere it can reach, the same constraint as Claude Duet.

**3. Claude Duet.** Not tested; Duet is a waitlisted preview. Paste the routine prompt from the `morning-plate` skill ("Setting up the routine") and name a connected-drive folder as the workspace. See [DUET.md](DUET.md).

## Verify

```bash
python3 scripts/check_plugin.py && claude plugin validate . --strict --profile directory
python3 scripts/plate_lint.py examples/sample-plate.md        # PASS
python3 scripts/plate_lint.py examples/sample-plate-bad.md    # FAIL, 13 planted defects
python3 scripts/selftest.py                                   # due.py, surfaced.py, init_workspace.py: all checks PASS
python3 scripts/selftest_straight.py                          # straight talk: hook, on/off, eval harness on a fake claude, free, 42 checks PASS
python3 scripts/straight_eval.py validate                     # eval cases and rubric are well formed, free
python3 scripts/straight_eval.py run                          # prints how many calls a real run makes; add --go to spend them
python3 sandbox/selftest_sandbox.py                           # Duet sandbox connectors + grader, free, all checks PASS
python3 sandbox/duet_sandbox.py                               # the Duet sandbox itself: real Opus runs, uses your usage
```

## Privacy

What it reads: what you paste into a Claude Code session, the plugin's own files, your workspace (`~/plate` unless you name another folder, including its history, notes, and drafts), any other folder or repo you point it at, and, only if you have connected them in Claude yourself, your mail and calendar through your own connectors. It reads mail and calendar; it never sends, replies, RSVPs, trashes, or deletes. Reply and decline drafts go into your mail connector's drafts folder or your workspace, and you send them.

What it stores: the Plate, its history, notes, drafts, and tables, as plain Markdown in your workspace on your own disk (or the connected-drive folder you name for Claude Duet). Setup adds the workspace path to the `.gitignore` of a git repo that contains the workspace. `/straight always` writes one empty file, `.off-my-plate-straight-talk`, in your Claude config folder, and a session-start hook checks for it; `/straight never` deletes it. The optional scheduler example logs errors to `/tmp`, the optional sandbox writes its runs to your temp folder, and the optional straight-talk eval writes its runs (the test messages, the replies, the scores) to `evals/runs/` inside the plugin folder. Nothing else.

What leaves your machine: only what Claude itself processes under your Claude account, and the drafts your connectors save in your own accounts. Nothing goes to the plugin's author. No telemetry, no analytics, no accounts. None of its scripts open a network connection; the optional morning script, sandbox, and straight-talk eval start `claude` on your own login.

### In ChatGPT and Codex

This part covers the ChatGPT and Codex version. Everything else in this section describes the Claude version.

**What it reads:** what you paste or attach in the conversation, the plugin's own instructions, and, only if you say so, the plugin's notes in one folder and the parts of your connected mail or calendar the job needs. That can include names, email text, appointments, to-dos, and amounts owed. You can paste just the parts that matter and take private details out first. It is told to skip things like one-time codes, bank statements, ID documents, and health records, and to leave passwords, account numbers, and medical details out of what it writes.

**Why:** to sort your list, work out your real hours, find what fell through, and write drafts. Nothing else.

**Who gets it:** nothing goes to the plugin's author. The plugin has no server, no database, no account, no telemetry, and no analytics. Your conversation is handled by OpenAI under your account and [OpenAI's privacy policy](https://openai.com/policies/privacy-policy/). Any app you connect follows its own policy.

**How long it is kept:**
- By the plugin's author: never collected, so never kept.
- In ChatGPT: a saved chat stays until you delete it. OpenAI says deleted chats are scheduled for permanent deletion within 30 days, with exceptions such as security and legal obligations. Files you upload can follow different rules. [OpenAI's retention page](https://help.openai.com/en/articles/8983778-chat-and-file-retention-policies-in-chatgpt) has the details, and a work or school account may have its own.
- In Codex, signed in with ChatGPT: OpenAI's own terms and [privacy policy](https://openai.com/policies/privacy-policy/) decide how long your content is kept. The time depends on the kind of data, how it is used, and your settings, and we did not find a separate figure for Codex (checked December 15, 2026). OpenAI's [Codex help page](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) says which terms apply. Work that runs on your own computer can also leave session files there until you remove them.
- Your carry-over note, and files in a folder you chose: until you delete them.
- A draft you asked it to save in your mail app: it stays in that account, where you can edit, send, or delete it. How long your mail provider keeps it is up to that provider and your settings.

**What you control:** delete the chat, delete your note or folder, disconnect an app in your ChatGPT or Codex settings, or uninstall the plugin. The author holds none of your data, so there is nothing to request from us. Questions: open an issue on this repository, and leave private details out of it because issues are public.

## What it will not do

Send, reply, post, pay, book, cancel, sign, or delete. Invent a deadline. Give you five options. Lecture you about consistency. Make a medical claim; brain states are a way to size a day, not a diagnosis.

Author: Inspired Spitfire. The Brain-State System (Feral, Froggy, Foggy, Fried) is her framework. Skill internals are plain so you can run them in your own voice.

Straight talk is adapted from [i-have-adhd](https://github.com/ayghri/i-have-adhd) by Ayoub Ghriss (MIT): the idea, the shape of the rules, and the shape of the eval are his; the wording, the evidence rule, and the brain-state sizing are ours. His license notice is in [THIRD-PARTY.md](THIRD-PARTY.md).

She Rebels 🤘
