# Install

## Claude Code (tested)

```
/plugin marketplace add InspiredSpitfire/adhd-off-my-plate
/plugin install adhd-off-my-plate@adhd-off-my-plate
```

Then `/setup` for the Plate, and `/straight` for straight talk. `/straight always` keeps it on for every new session; `/straight never` undoes that. The always-on hook needs `python3` on your PATH; there is no PowerShell or `sh` fallback, so on a machine without `python3` always-on does nothing and `/straight` still works per session.

With always-on set, the notice is printed again after a `/clear`, a resume, or a compaction. "stop straight talk" holds for the conversation you said it in.

## Codex (0.3.0 tested 2026-12-08, Codex CLI 0.174)

```
codex plugin marketplace add InspiredSpitfire/adhd-off-my-plate
codex plugin add adhd-off-my-plate@adhd-off-my-plate
```

To update later: `codex plugin marketplace upgrade adhd-off-my-plate`.

What was checked, on version 0.3.0: the install, the skills loading, and the Plate lint running from Codex's installed copy. A full `plate-triage` run on the sample brain dump was also done in Codex from an unpacked 0.3.1 ZIP, and its Plate passed the lint. 0.3.1 has not been installed through the marketplace yet. What you get: all eight skills and the five Plate scripts. Codex has no `/plate` or `/setup`, so ask in words or name the skill: "use plate-triage on this brain dump", "set up my Off My Plate workspace". Straight talk only starts when you ask for it by name: "use $straight-talk for the rest of this session". The `/straight always` hook and the reviewer agent are Claude Code features and do not load.

## ChatGPT and Dots

A Dot has no installer of its own and cannot install from a GitHub link in chat. It uses the plugins installed on your ChatGPT account. As of 2026-12-08 OpenAI documents three ways in, and none of them has been run end to end with this plugin yet:

| Route | Who can do it | Steps |
|---|---|---|
| Connected computer | Anyone whose Dot has a computer connected | Do the Codex install above on that computer. The Dot reaches the skills through it. |
| Workspace | A workspace admin | Admin console → Plugins → Add → Import marketplace, with this repo's URL. Or Upload plugin, with the ZIP below. |
| Plugin directory | The publisher, once | Upload the ZIP at platform.openai.com/plugins and submit it for review. After approval and a separate Publish step it is listed in the directory, and people whose plan, workspace, and region allow plugins can install it from Plugins in ChatGPT. OpenAI says a Dot can use the plugins on its account; this plugin has not been run inside a Dot. |

Build the ZIP:

```
python3 scripts/build_openai_plugin.py build
```

It runs a preflight on the Codex manifest, the marketplace entry, and every skill (the rules listed in the script, not OpenAI's full validator, which still runs when you upload), then writes `dist/adhd-off-my-plate-<version>-openai.zip`. The ZIP carries the skills, the rulebook, the templates, and the Plate scripts. It leaves out the hooks (a submission with hooks is rejected), the Claude Code commands and reviewer agent, and the eval and sandbox folders. `check` instead of `build` runs the rules and writes nothing.

Not confirmed: whether a personal account (no workspace) can upload a ZIP. The ZIP has not been uploaded anywhere yet, so OpenAI's own validation and skill scan have not seen it.

## Other agents (untested)

The files below follow each agent's published plugin layout. **None of them has been run on its agent yet.** If one fails to load, that is a bug: open an issue with the error.

What carries over: the skills are plain Markdown, so `straight-talk` should work anywhere skills load. What may not: the `/straight` command, the always-on hook, and the Plate scripts are Claude Code features, and the Plate skills expect a shell with `python3` plus mail and calendar connectors.

| Agent | File it reads | What you should get |
|---|---|---|
| Cursor | `.cursor/skills/straight-talk/SKILL.md` | Straight talk only, when the repo is open in Cursor. Or copy that folder into your own project's `.cursor/skills/`. |
| Gemini CLI | `gemini-extension.json`, `GEMINI.md` | Straight talk on for every reply (the context file imports the rules), with a pointer to the Plate rulebook. |
| Qwen Code | `qwen-extension.json` | The skills folder. |
| Kimi Code | `kimi.plugin.json` | The skills folder. |

**Not covered:** OpenCode, Pi, OMP, Antigravity, and Grok have no manifest here. No translated install docs.

Any other agent: paste `skills/straight-talk/SKILL.md` (everything under the second `---`) into its custom instructions. That is the whole mode.

## Turning it off

"stop straight talk" or "normal mode" in the conversation. On Claude Code, `/straight never` also removes the always-on flag file (`.off-my-plate-straight-talk` in your Claude config folder).
