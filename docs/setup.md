# Setup

**`/b1tplan setup` writes your [project file](project-file.md).** The agent drafts it, you correct it, and `ok` writes
it.

```
your repository ─┐
                 ├─▶ a draft ─▶ sources tried ─▶ one screen ─▶ ok ─▶ the file
this session's   │                                  ▲    │
tools and MCP ───┘                                  └────┘ your changes
```

| it asks, at most | why the agent cannot know |
|---|---|
| Who lives with the result? | a README may not say it; you confirm the guess |
| Which facts live outside the repository, and what reads them? | a live system may be named nowhere |
| Is anything decided, but written nowhere? | only you remember it |

**Run it again when the project has moved on.** It shows only what differs:

```
+ new    a document, a decision record, an MCP server
- gone   a path or a command that no longer exists
         every other line stays as you wrote it
```

- **Every question comes with a guess**, and one the repository answers is not asked. `ok` accepts them all.
- **It writes one file**, only after your `ok`, and does not commit it.
- **Each source is tried once**, after a check that it only reads. The screen says `tried`, `no key here` or why not.
- **A connection only you have is marked**: teammates and cloud sessions lack it.
- **A plan tells you when the file is stale**: it names the dead path or command in one line.
- **To pin a version of the skill**, install it by its tag: `npx skills add alxb1t/b1tplan@v0.3.0`.
