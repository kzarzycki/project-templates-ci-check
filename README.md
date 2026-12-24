# ci-check

A new software/python project.

## Setup

```bash
mise install                  # the pinned tools
mise run setup:dev            # install dependencies and the git hooks
mise run check                # lint + unit tests, as CI runs them
```

## Engineering loop

Agents run the `engineering-loop` skill for every change, as the line under the title of `AGENTS.md` tells them. To work without it, set `workflow.enabled: false` in your `.agents/loop.local.yml` (gitignored), and the agent won't load the skill. Where `.gatekeeper.yml` keeps `land.require_trail` on (the default), your PR still needs the loop's approvals to merge.

## License

Unlicensed — all rights reserved.
