# How b1tplan works

A plan is a set of decisions. Most of them are tactics: how exactly a thing is built. A person who is asked about
every one of them gets tired and stops reading. b1tplan puts to the person only the decisions that are theirs.

```
┌──────────────────────────────┐      ┌──────────────────────────────┐
│ the person: strategy         │      │ the agent: tactics           │
│ what is made, and why        │      │ how exactly                  │
│ decides from proposals       │      │ finds the facts, proposes    │
└──────────────────────────────┘      └──────────────────────────────┘
```

## The flow

```
1 subject ─▶ 2 facts ─▶ 3 tree ─▶ 4 round ─▶ 5 answer ─▶ 6 summary ─▶ ok
                                     ▲           │
                                     └───────────┘  the next frontier
```

| step | what happens | who |
|---|---|---|
| 1. The subject | The agent says back what it understood and asks about the what and the why. A clear task skips the questions. | both |
| 2. Facts | Sub-agents read the code, the documents and the web. | the agent |
| 3. The decision tree | Every choice is listed with what it rests on, and sorted by the notice test. | the agent |
| 4. A round | One screen of 3 to 5 proposals, the weightiest first. | the agent |
| 5. The answer | A short reply. What is not named is accepted. | the person |
| 6. The summary | One screen: a picture of the whole, what and why, what "done" looks like. | both |

## The notice test

Each choice is asked one question: **would the people who use the product notice which way it went?**

```
                        ┌─ noticed, or hard to undo ───▶ a proposal for the person
a choice ─▶ noticed? ───┤
                        └─ not noticed, easy to undo ──▶ a tactic, settled without a question
```

Nothing is settled out of sight. Every screen ends with the count of those tactics, `show` lists each with its
reason, and the summary names the three that cost the most to undo. The person can change any of them.

## The decision tree and the frontier

A choice rests on another when its answer changes with the other's. A round holds only the frontier: the proposals
that rest on nothing still open.

```
round 1          round 2             round 3
┌───┐
│ 1 │──────────▶ ┌───┐
└───┘            │ 4 │────────────▶ ┌───┐
┌───┐       ┌──▶ └───┘              │ 6 │
│ 2 │───────┘    ┌───┐              └───┘
└───┘            │ 5 │
┌───┐            └───┘
│ 3 │
└───┘
```

When an answer changes a proposal, the agent walks down the tree from it. A proposal that no longer stands is open
again, even one that was accepted. The talk aims for three rounds.

## A proposal

```
**1. <the solution, in one line>**
<a picture of its shape>
Why: <what it gains for the goal>
A: <another solution>: <what it gains, what it costs>
B: <another>: <what it gains, what it costs>
```

## The end

The summary is one screen. `ok` closes the plan and the agent stops; doing the work is the next request. `ok write`
also saves the plan to a file, for a reader with no memory of the talk.
