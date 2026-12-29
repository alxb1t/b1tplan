# b1tplan

**A planning skill for coding agents: see the solutions as pictures, and pick one before any code is written.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/choice-dark.png">
  <img src="docs/diagrams/choice-light.png" alt="You ask for due dates in a todo list. The agent draws two solutions side by side: 2, late tasks first, and 2a, keep my order. You answer 2a.">
</picture>

## Try it

```
npx skills add alxb1t/b1tplan
```

Add `-g` to have it in all your projects. Then give your agent a task:

```
/b1tplan add due dates to the tasks
```

[Answer](docs/replies.md) `ok`, `2a`, or in your own words. It stops at the plan: building it is your next request.
Tested in Claude Code.

## See it run

A real session, its waits cut. Or [step through it at your own pace](https://alxb1t.github.io/b1tplan/).

![A terminal: b1tplan shows three proposals for due dates in a todo list, the answer 2a changes the plan, ok closes it](docs/gif/demo.gif)

## Is it for your work?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/fit-dark.png">
  <img src="docs/diagrams/fit-light.png" alt="Good for your work when: you know what, but not yet how; a wrong choice is hard to undo; the facts are in many places; a picture tells you more than text. Not when: it is one line, just ask for it; you want to settle every detail; nobody is there to answer; you want it built at once.">
</picture>

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/flow-dark.png">
  <img src="docs/diagrams/flow-light.png" alt="You give the task, what is made and why. The agent reads the facts and draws solutions, now and after. You pick: ok, 2a, or your own words. Rounds go on until nothing is open, and the plan is one screen.">
</picture>

**The picture fits the choice:** a result, a flow, or a screen. A choice with no shape gets none. In your terminal the
pictures are plain text, as in the recording.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/kinds-dark.png">
  <img src="docs/diagrams/kinds-light.png" alt="A flow, now and after: a reminder is added between booking and visit. A screen: a calendar beside the visits of the day.">
</picture>

- **[Few decisions](docs/who-decides.md) reach you:** what your users would notice, or what is hard to undo. `show` lists the rest.
- **It knows your project:** `/b1tplan setup` writes a [file](docs/project-file.md) with its users, decisions and sources.
- **Planning changes nothing:** it [reads, plans and stops](docs/flow.md).
