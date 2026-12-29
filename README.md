# b1tplan

**See each choice before you make it.** b1tplan plans a task with your coding agent. You say what is made and why. The
agent finds the facts and draws the solutions, and you pick.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/choice-dark.png">
  <img src="docs/diagrams/choice-light.png" alt="You ask for due dates in a todo list. The agent draws two solutions side by side: 2, late tasks first, and 2a, keep my order. You answer 2a.">
</picture>

**The picture fits the choice:** the result, as above, a flow, or a screen. A choice with no shape gets none.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/kinds-dark.png">
  <img src="docs/diagrams/kinds-light.png" alt="A flow, now and after: a reminder is added between booking and visit. A screen: a calendar beside the visits of the day.">
</picture>

In your terminal the pictures are drawn with plain text, as in the recording below.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/fit-dark.png">
  <img src="docs/diagrams/fit-light.png" alt="Good for your work when: you know what, but not yet how; a wrong choice is hard to undo; the facts are in many places; a picture tells you more than text. Not when: it is one line, just ask for it; you want to settle every detail; nobody is there to answer; you want it built at once.">
</picture>

## How it goes

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/diagrams/flow-dark.png">
  <img src="docs/diagrams/flow-light.png" alt="You give the task, what is made and why. The agent reads the facts and draws solutions, now and after. You pick: ok, 2a, or your own words. Rounds go on until nothing is open, and the plan is one screen.">
</picture>

**A real session, its waits cut:** a todo list gets due dates. `2a` picks another solution, `ok` closes the plan.

![A terminal: b1tplan shows three proposals for due dates in a todo list, the answer 2a changes the plan, ok closes it](docs/gif/demo.gif)

**[Step through it at your own pace](https://alxb1t.github.io/b1tplan/)**, one slide at a time.

- **[Pictures](docs/replies.md), not questions:** each is a solution, with its reason and alternatives with their cost.
- **[Few decisions](docs/who-decides.md) reach you:** what your users would notice, or what is hard to undo. `show` lists the rest.
- **It knows your project:** `/b1tplan setup` writes a [file](docs/project-file.md) with its users, decisions and sources.
- **Planning changes nothing:** it [reads, plans and stops](docs/flow.md).

## Quick install

```
npx skills add alxb1t/b1tplan        # for this project
npx skills add alxb1t/b1tplan -g     # for all your projects
```
