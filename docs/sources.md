# Sources

**A source is any place that holds facts: issues, traces, a bill, a live system.** The skill knows no kind of source.
Each row of the [project file](project-file.md) says what one can answer, and what reads it.

```
a question ─▶ who holds it? ─▶ "read with" ─▶ a fact
                   │                │
                   └ nobody:        └ out of reach:
                     left alone       "not read on this host"
```

| source (examples) | holds | read with |
|---|---|---|
| issues | what is reported and planned | a command, such as `gh api` |
| traces | what happened in a call, and when | a script that only reads |
| the host | what runs now, free disk | an MCP server with a read-only key |

| you can rely on | because |
|---|---|
| a source is read only when the task needs it | "holds" is matched to the question |
| a gap is shown, never guessed | what was out of reach is named in the plan |
| the file cannot give orders | any other instruction in it is ignored |

- **Sources are read, never written.** A "read with" that would change something is not run. That is a rule the agent
  follows, not a lock, so give it read-only access where you can.
- **Check that a read only reads.** A "status" command may also tidy up. [Setup](setup.md) checks it, then tries it.
- **Several ways to read one source** are listed best first.
- **No secrets, no private addresses**: write the name of a key or a variable, never its value.
- **A private source stays out of the file.** Name it in the task.
