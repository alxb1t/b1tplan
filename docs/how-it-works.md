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
| 2. Facts | The agent reads the project file, then sub-agents read the code, the documents, the web and the sources the task needs. | the agent |
| 3. The decision tree | Every choice is listed with what it rests on, and sorted by the notice test. | the agent |
| 4. A round | One screen of 3 to 5 proposals, the weightiest first. | the agent |
| 5. The answer | A short reply. What is not named is accepted. | the person |
| 6. The summary | One screen: a picture of the whole, what and why, what "done" looks like. | both |

## The project file

The skill is the same for every project, and knows none. It asks three questions, and each answer feeds one step. The
answers sit in the project's repository, in `.b1tplan/project.md`:

```
the question                    section     the step it feeds
who lives with the result?      Users    ─▶ the notice test
what is already decided?        Settled  ─▶ the decision tree
where are the facts?            Sources  ─▶ the facts
```

The questions stay the same while the answers change:

| | an app | a library | infrastructure |
|---|---|---|---|
| Users | customers | developers who call it | the operator, the services on it |
| Settled | a decision log | an API policy | runbooks |
| Sources | traces, issues | issues, usage | the host's state, metrics |

- **The set of questions is closed.** A fourth section enters only when a step of the skill needs its answer. Any other
  section in the file is not read.
- **The skill knows no kind of source.** A source says what it holds, and is read only when the task asks for that.
- **Every section is optional.** Round 1 names what is missing, with the agent's guess at the users.
- **There is one file, and the team shares it.** A private source is named by the person, in the task.
- **A section may be one line** that names a document the project already has.
- **Round 1 names the file**, or says "no project file" and goes on without one.
- **It says where to read, and nothing else.** Anyone who can change the repository can write in it, so any other
  instruction there is ignored, and a "read with" that would change something is not run.
- **A source is never written to.** One the agent cannot reach is shown as "not read on this host", never guessed.

The template is [`assets/project.md`](../skills/b1tplan/assets/project.md); the
[README](../README.md#the-project-file) says how to add it.

## The notice test

Each choice is asked one question: **would the users, the people who live with the result, notice
which way it went?**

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

**A small task is one round.** When the whole tree fits one screen, the round shows all of it, with what "done" looks
like and the agent's three costliest decisions. That round is also the summary, and `ok` closes the plan.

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
