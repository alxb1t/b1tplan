# setup: the project file

Create or update `.b1tplan/project.md` in the root of the repository the person is in. You draft it, the person says
`ok`, you write it. That one file is all you write, and you do not commit it.

## 1. Read

- The project file, when there is one: then section 5 holds too.
- [The template](../assets/project.template.md): its three sections, and the rules in its comments.
- The repository: its README, its instructions for agents, its documents, its decision records, its configuration, the
  names in an example environment file. Never open a real one.
- What this session is connected to: MCP servers, command-line tools, skills.

Draft each section from what you read:

- **Users**: who lives with the result, and what they do with it.
- **Settled**: the documents that record decisions. A plan or a roadmap that decides nothing is not one.
- **Sources**: where the facts are that a search of the repository does not find.

## 2. Try each source

- First find out what its "read with" does, from its code, its help or its documents. A harmless name proves nothing: a
  "status" command may also tidy up. When you are not sure that it only reads, do not run it.
- Then make one small read, and note the result: `tried`, `no key here`, `not tried: <why>`. Show no key and no
  personal data.
- A connection that only this person has, and the repository does not configure, is marked "personal connection": others
  lack it.
- A source with no way to read it says "to fill".

## 3. One screen

Show the draft, each line with the place you read it, each source with its result. Under it, at most these three
questions, each with your guess, written as the line it would add. Leave out one that the repository answers.

1. Who lives with the result?
2. Which facts live outside the repository, and what reads them?
3. Is anything decided, but written nowhere?

End with: `Reply ok and I write it, or name what you change: 2 and your words.` Then wait. A change brings the screen
again.

## 4. Write

- On `ok`, write what the screen showed, word for word, in the template's shape: no comments, no brackets, no results of
  your tries. Leave out an empty section.
- A key or a private host is named by its variable, never by its value or address. A public address is fine. A private
  source stays out: say so.
- Close with the path, what is still "to fill", and that the file is not committed.

## 5. When the file exists

- Compare it with the project today, and show only what differs: `+` for what is new, `-` for what is gone.
- **Gone** is a path that does not exist or a command that was removed. A source out of reach here is not gone: another
  host may reach it.
- Keep every other line as it is, word for word.
- With nothing to change, say "up to date" and write nothing.
