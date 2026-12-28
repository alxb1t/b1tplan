# b1tplan

**Plan a task with a coding agent, and decide only what matters.** You say what is made and why. The agent finds the
facts and works out how.

```
your task ─▶ facts ─▶ proposals ─▶ "ok" or "1a" ─▶ the plan
             agent        ▲              │         one screen
                          └─ next round ─┘
```

| good for your work when | not when |
|---|---|
| you know what you want, but not yet how | the change is one line: just ask for it |
| a wrong choice is hard to undo | you want to settle every detail yourself |
| the facts are spread over code, documents and live systems | nobody is there to answer |
| long lists of questions tire you | you want it built at once: it stops at the plan |

**What you see, and what you answer** (an example):

```
1. Reminders go out the evening before
   now    booking ────────────────▶ visit
   after  booking ──▶ reminder ───▶ visit      you:  ok
   Why: people forget, and the slot is lost          1a
   A: two hours before: too late to refill           1 and your own words
```

- **Proposals, not questions:** each has a reason and alternatives with their cost, and a picture when it has a shape.
- **Few decisions reach you:** what your users would notice, or what is hard to undo. `show` lists the rest.
- **It knows your project:** one [file](docs/project-file.md) says who it is for, what is decided, where the facts are.
- **It changes nothing:** it reads, plans and stops.

```
git clone https://github.com/alxb1t/b1tplan && ln -s "$PWD/b1tplan/skills/b1tplan" ~/.claude/skills/b1tplan
```

Then `/b1tplan <your task>`. For another agent, link the folder into its [skills](https://agentskills.io) folder.
Read on: [flow](docs/flow.md) · [who decides](docs/who-decides.md) · [rounds](docs/rounds.md) ·
[replies](docs/replies.md) · [project file](docs/project-file.md) · [sources](docs/sources.md) · [license](LICENSE)
