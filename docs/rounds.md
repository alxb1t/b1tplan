# Rounds

**A round shows only the proposals that can be answered now.** A choice *rests on* another when its answer changes
with the other's. Together they form the decision tree, and what rests on nothing open is the *frontier*.

```
round 1          round 2          round 3
┌───┐            ┌───┐            ┌───┐
│ 1 │───────────▶│ 4 │───────────▶│ 6 │
└───┘       ┌───▶└───┘            └───┘
┌───┐       │    ┌───┐
│ 2 │───────┘    │ 5 │
└───┘            └───┘
┌───┐              ▲
│ 3 │──────────────┘
└───┘
```

| you | what happens to the tree |
|---|---|
| accept 1 and 2 | 4 can be asked now |
| change 1 | 4 and 6 are looked at again, even if you had accepted them |
| say `enough` | what is open is settled as recommended, and marked so |

- **A round is one screen**: at most 50 lines, with 3 to 5 proposals.
- **Its first line is the progress**: `Round 2 · 3 proposals · about 2 wait`.
- **The next message opens with one line** on how your changes were understood.
- **A small task is one round.** When the whole tree fits one screen, that round is also the summary: it adds what
  "done" looks like and the agent's three costliest decisions, and `ok` closes the plan.
