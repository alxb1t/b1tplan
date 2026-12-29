# The project file

**One file teaches the skill your project: `.b1tplan/project.md`, in the root of your repository.** The skill asks
every project the same three questions, and each answer feeds one step.

```
who lives with the result?   Users    ─▶ who decides
what is already decided?     Settled  ─▶ the decision tree
where are the facts?         Sources  ─▶ the facts
```

| | an app | a library | infrastructure |
|---|---|---|---|
| Users | customers | developers who call it | the operator, the services on it |
| Settled | a decision log | an API policy | runbooks |
| Sources | traces, issues | issues, usage | the host's state, metrics |

**`/b1tplan setup` makes it**: the agent drafts the answers, you correct them, and it [writes the file](setup.md).

- **It is optional, and so is each section.** You can also fill in the
  [template](../skills/b1tplan/assets/project.template.md) by hand. Round 1 names the file and what it lacks, or says
  "no project file".
- **What is settled is not proposed again.**
- **A section may be one line** that names a document you already have.
- **There is one file, and the team shares it.** A session in the cloud clones it with the code.
- **The three questions are all there is.** A fourth section enters only when a step of the skill needs it.
- **It says where to read, and nothing else**: see [sources](sources.md).
