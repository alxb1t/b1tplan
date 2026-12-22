# b1tplan

A skill for planning a technical task with a coding agent. **You decide what is made and why. The agent finds the
facts and decides how.**

```
subject ─▶ facts ─▶ rounds of proposals ─▶ summary ─▶ ok
  you        sub-      you reply short       one       a file,
  agree      agents    the tree recomputes   screen    or not
```

- **The subject first.** The agent says back what it understood and asks only about the what and the why.
- **Facts are the agent's.** It reads the code, the documents and the web, with sub-agents, and never asks you what
  it can look up.
- **Proposals, not questions.** Each is a solution with a picture, a reason, and its alternatives with their cost.
- **One screen a round**, the weightiest proposal first.
- **Short replies.** What you do not name is accepted.
- **A decision tree.** An answer that changes a proposal reopens what rests on it.
- **A one-screen summary** of what is made and why closes the plan. Saving it to a file is your choice.

## Replies

| you say | it means |
|---|---|
| `ok` | every proposal on the screen |
| `2a` | proposal 2 becomes its alternative A |
| `2` and your own words | proposal 2 becomes what you said |
| `why 2` | the background of proposal 2 |
| `show` | what the agent decided itself, and why |
| `tree` | the decision tree, drawn |
| `enough` | settle the rest as recommended and go to the summary |
| `ok write` | on the summary: close the plan and keep it as a file |

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: the folder [`skills/b1tplan`](skills/b1tplan)
is the whole of it. Copy or link that folder into your agent's skills folder. For Claude Code:

```
git clone <this repository> b1tplan
ln -s "$PWD/b1tplan/skills/b1tplan" ~/.claude/skills/b1tplan
```

Then start a plan with `/b1tplan <what you want to plan>`.

## More

- [How it works](docs/how-it-works.md): the flow, step by step, with its diagrams.
- [AGENTS.md](AGENTS.md): the rules for changing the skill.

Licensed under [Apache-2.0](LICENSE).
