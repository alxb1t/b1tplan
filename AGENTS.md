# b1tplan: shared context for coding agents

This repository holds one skill, `b1tplan`, and the documents that explain it. The skill is the product: a person
runs it to plan a technical task with an agent.

## Layout

```
skills/b1tplan/     the skill, in the Agent Skills format (https://agentskills.io/specification)
├── SKILL.md        the whole instruction
├── scripts/        only when a script exists
├── references/     setup.md: how `setup` writes a project's file
└── assets/         project.template.md: the template of the file a project keeps, `.b1tplan/project.md`
docs/               documents for people: one topic a page; index.html is the slides on GitHub Pages
├── demo/           the todo list that the README's GIF plans for
└── gif/            the GIF: a real session, recorded again when a round looks different
README.md           is it for your work, and how to install it
```

## Rules

- **The skill stays short.** `SKILL.md` is under 1,000 words. A new rule replaces an old one, or it proves on a real
  run that it changes what the agent does.
- **The skill stands alone.** It names no project, no tool of one host and no other skill.
- **The format is the standard's.** `name` matches the folder; the frontmatter holds only fields of the standard.
- **A change to the skill moves `metadata.version`** and says in its commit what a person will see differently.
- **That commit on `main` gets the tag**, `v` and the version. A tag never moves: a fix is a new version.
- **The README and `docs/` say what `SKILL.md` says**, the reply table in `docs/replies.md` too. Change them in the
  same commit.
- **A page is one screen**: 40 lines, the README 70; one topic, in one shape: a line, a picture, a table, bullets.
- **A diagram is ASCII**, at most 76 columns. Only the README's flow is drawn: `docs/flow-diagram`, in Excalidraw.

## Checks

- **`make check` passes before a commit.** It needs `npx` and `uvx`, and runs four checks:
  - `agnix`: the skill and this file, against the standard's rules;
  - `rumdl`: the Markdown, and the links between the files;
  - `awk`: the word budget of `SKILL.md`, and the lines of each page.
- **The tools' versions are pinned in the `Makefile`.** Moving one is a change of its own.
- **`agnix` does not see a frontmatter field outside the standard**: check that by eye.
