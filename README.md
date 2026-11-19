# second-brain

A Claude Code plugin for building a second brain that you and your agents work from: one home folder with a map to everything else, structured so agents find their way.

## Install

In Claude Code:

```
/plugin marketplace add robertsinke/second-brain
/plugin install second-brain@second-brain
```

Then start a session in the folder that holds your projects and ask for a home repo, or run `/second-brain:setup-home-repo`.

## What you get

| Skill | What it does | By |
|---|---|---|
| `setup-home-repo` | Sets up one home folder that every agent session starts in, with a map to your other projects. The agent inventories, asks you in rounds, and changes nothing until you approve. | [Matt Pocock](https://www.aihero.dev/the-home-repo-pattern), packaged as a skill. His setup prompt, unchanged. |
| `icm-architect` | Turns a process, idea or body of knowledge into a workspace where the folder structure guides the agent. Installed automatically as a dependency. | [RinDig](https://github.com/RinDig/icm-architect) |

## Recommended alongside it

Each is in this marketplace, pinned to a commit I have reviewed. Install the ones you want:

```
/plugin install task-management@second-brain
/plugin install compound-engineering@second-brain
/plugin install open-knowledge@second-brain
```

- **[OpenKnowledge](https://openknowledge.ai)**: the editor where you and your agents work on the same markdown files. Install the app from its site; the `open-knowledge` plugin adds the skills that teach your agent to work in it.
- **[task-management](https://github.com/ttorres33/task-management)** by Teresa Torres: markdown tasks with today, this-week and next-week views.
- **[compound-engineering](https://github.com/EveryInc/compound-engineering-plugin)** by Every: brainstorm, plan, review, and compound what you learn into reusable knowledge.

## Updates

Third-party plugins are pinned to exact commits, so nothing changes under you until I review it and publish a release.

To receive releases, turn on auto-update for the `second-brain` marketplace under **Marketplaces** in `/plugin`, or update by hand:

```
claude plugin marketplace update second-brain
claude plugin update second-brain
```

## Maintaining (for me)

1. `python3 scripts/update-pins.py` lists pins that are behind upstream, each with a compare link to review. A weekly GitHub Action does the same and opens a pull request.
2. After review: `python3 scripts/update-pins.py --apply` (add `--only name` to move one pin) moves the pins, bumps the `second-brain` version and adds a CHANGELOG entry.
3. `claude plugin validate .`, commit, push, then tag the release from `plugins/second-brain` with `claude plugin tag --push`.

## License

MIT for this repository. Each pinned plugin keeps its own license; see its repository.
