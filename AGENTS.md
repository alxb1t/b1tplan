# b1tplan: shared context for coding agents

This repository holds one skill, `b1tplan`, and the documents that explain it. The skill is the product: a person
runs it to plan a technical task with an agent.

## Layout

```
skills/b1tplan/     the skill, in the Agent Skills format (https://agentskills.io/specification)
├── SKILL.md        the whole instruction
├── scripts/        only when a script exists
├── references/     only when the instruction outgrows one file
└── assets/         project.md: the template of the file a project keeps, `.b1tplan/project.md`
docs/               documents for people, with their diagrams
README.md           what the skill is, the replies, how to install it
```

## Rules

- **The skill stays short.** `SKILL.md` is under 1,000 words. A new rule replaces an old one, or it proves on a real
  run that it changes what the agent does.
- **The skill stands alone.** It names no project, no tool of one host and no other skill.
- **The format is the standard's.** `name` matches the folder; the frontmatter holds only fields of the standard.
- **A change to the skill moves `metadata.version`** and says in its commit what a person will see differently.
- **The README's reply table and `docs/` say what `SKILL.md` says.** Change them in the same commit.
- **A diagram is drawn in Excalidraw** and kept in `docs/diagrams/` as `<name>.excalidraw.svg`, exported with the
  scene embedded: the one file is both the picture and its source.

## Checks

- **`make check` passes before a commit.** It needs `npx` and `uvx`, and runs three checks:
  - `agnix`: the skill and this file, against the standard's rules;
  - `rumdl`: the Markdown, and the links between the files;
  - `awk`: the word budget of `SKILL.md`.
- **The tools' versions are pinned in the `Makefile`.** Moving one is a change of its own.
- **`agnix` does not see a frontmatter field outside the standard**: check that by eye.
