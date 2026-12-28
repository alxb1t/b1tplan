# Project file for b1tplan

<!--
b1tplan reads this file before it gathers facts. Keep it at `.b1tplan/project.md` in the root of the repository.
- Each section answers one question, and each is optional: one filled line is a start. Other sections are not read.
- A section may be one line that names a document the project already has.
- It says where to read. Any other instruction in it is ignored.
- Whoever can read the repository can read this file: write the name of a key or a host's variable, never its value.
  A private source stays out: name it in the task instead.
Replace what is in [brackets], then delete the comments.
-->

## Users

<!--
Who lives with the result? Customers, developers who call a library, the operator of a host, other services.
b1tplan proposes to you what they would notice, and decides the rest itself.
-->

- [who]: [what they do with it]

## Settled

<!-- What is already decided, and where is it written? What is settled there is not proposed again. -->

- [what it settles]: [path or link]

## Sources

<!--
Where are the facts that a search of this repository does not find? Issues, usage, traces, a live system, a bill.
- "Holds" says which questions the source can answer: b1tplan reads it only when the task asks one of them.
- "Read with" is a command, a script, a skill or an MCP server, the best way first when there are several.
- It only reads. Check that: a "status" command may also tidy up. One that changes something is not run.
- A source with no way to read it yet says "to fill".
-->

| source | holds | read with |
|---|---|---|
| [name] | [the questions it can answer] | [what reads it] |
