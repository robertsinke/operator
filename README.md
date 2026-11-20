# operator

A Claude Code marketplace for operators who work with agents. Add it once, then install the plugins you want.

```
/plugin marketplace add robertsinke/operator
```

## Plugins

### second-brain

A second brain you and your agents work from. Installing it installs everything below.

```
/plugin install second-brain@operator
```

Then start a session in the folder that holds your projects and run `/second-brain:setup-home-repo`.

| Part | What it does | By |
|---|---|---|
| `setup-home-repo` | Sets up one home folder that every agent session starts in, with a map to your other projects. The agent inventories, asks you in rounds, and changes nothing until you approve. | [Matt Pocock](https://www.aihero.dev/the-home-repo-pattern), his setup prompt unchanged, packaged as a skill |
| `icm-architect` | Turns a process, idea or body of knowledge into a workspace where the folder structure guides the agent. | [RinDig](https://github.com/RinDig/icm-architect) |
| `task-management` | Markdown tasks with today, this-week and next-week views. | [Teresa Torres](https://github.com/ttorres33/task-management) |
| `compound-knowledge` | Brainstorm, plan, review, execute and save what you learn, so the next cycle starts smarter. | [Every](https://github.com/EveryInc/compound-knowledge-plugin) |
| `open-knowledge` | Skills for [OpenKnowledge](https://openknowledge.ai), the editor where you and your agents work on the same markdown files, plus `okf-knowledge-base` for the Open Knowledge Format. Install the app from its site. | [Inkeep](https://github.com/inkeep/open-knowledge-skills) |

### Pick and choose

Every part above is also its own plugin in this marketplace, if you want only some of them:

```
/plugin install icm-architect@operator
/plugin install task-management@operator
/plugin install compound-knowledge@operator
/plugin install open-knowledge@operator
```

## Updates

Third-party plugins are pinned to exact commits, so nothing changes under you until I review it and publish a release.

To receive releases, turn on auto-update for the `operator` marketplace under **Marketplaces** in `/plugin`, or update by hand:

```
claude plugin marketplace update operator
claude plugin update second-brain
```

## Maintaining (for me)

1. Every Monday a GitHub Action checks each pin against upstream and opens a pull request with a compare link per change. Run `python3 scripts/update-pins.py` to check by hand.
2. Review the linked changes and merge. The pull request already moved the pins, bumped the `second-brain` version and added a CHANGELOG entry. By hand: `python3 scripts/update-pins.py --apply` (`--only name` moves one pin).
3. Pull, run `claude plugin validate .`, then tag the release from `plugins/second-brain` with `claude plugin tag --push`.

## License

MIT for this repository. Each pinned plugin keeps its own license; see its repository.
