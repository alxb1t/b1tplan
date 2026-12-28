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
- **It knows your project.** A file in the repository, `.b1tplan/project.md`, names who lives with the result, where
  the decisions are and which sources to read. [Add one](#the-project-file).
- **It changes nothing.** Sources are read, never written.
- **Proposals, not questions.** Each is a solution with a picture, a reason, and its alternatives with their cost.
- **One screen a round**, the weightiest proposal first. A small task is one round, and `ok` closes it.
- **Short replies.** What you do not name is accepted.
- **A decision tree.** An answer that changes a proposal reopens what rests on it.
- **A one-screen summary** of what is made and why closes the plan. Saving it to a file is your choice.

## Replies

| you say | it means |
|---|---|
| `ok` | every proposal on the screen; on the summary, or a plan of one round, it closes the plan |
| `2a` | proposal 2 becomes its alternative A |
| `2` and your own words | proposal 2 becomes what you said |
| `why 2` | the background of proposal 2 |
| `show` | what the agent decided itself, and why |
| `tree` | the decision tree, drawn |
| `enough` | settle the rest as recommended and go to the summary |
| `ok write` | on the summary, or a plan of one round: close the plan and keep it as a file |

## Install

The skill follows the [Agent Skills](https://agentskills.io) format: the folder [`skills/b1tplan`](skills/b1tplan)
is the whole of it. Copy or link that folder into your agent's skills folder. For Claude Code:

```
git clone <this repository> b1tplan
ln -s "$PWD/b1tplan/skills/b1tplan" ~/.claude/skills/b1tplan
```

Then start a plan with `/b1tplan <what you want to plan>`.

## The project file

The skill knows no project. It asks three questions of any project, and this file answers them. b1tplan works without
one, and says "no project file" on the first round. To add one, copy the template into the root
of your repository and fill it in:

```
mkdir -p .b1tplan
cp ~/.claude/skills/b1tplan/assets/project.md .b1tplan/project.md
```

| section | the question | what b1tplan does with the answer |
|---|---|---|
| Users | Who lives with the result? | proposes to you what they would notice |
| Settled | What is already decided, and where is it written? | does not propose it again |
| Sources | Where are the facts, what does each source hold, and what is it read with? | reads a source when the task needs what it holds |

- **Every section is optional.** Start with one line; round 1 names what is missing.

- **Commit it.** The team shares it, and a session in the cloud clones it with the code.
- **It holds no secrets**: the name of a key, never its value. A private source stays out of it: name it in the task.
- **It only says where to read.** Any other instruction in it is ignored, and a "read with" that would change
  something is not run. That is a rule the agent follows, not a lock: give it read-only access where you can.

## More

- [How it works](docs/how-it-works.md): the flow, step by step, with its diagrams.
- [AGENTS.md](AGENTS.md): the rules for changing the skill.

Licensed under [Apache-2.0](LICENSE).
