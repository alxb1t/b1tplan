# The gate: `make check`. It needs npx and uvx; each tool's version is pinned here.
AGNIX := agnix@0.62.0
RUMDL := rumdl@0.4.4
SKILL := skills/b1tplan/SKILL.md
WORDS := 1000

.PHONY: check skill markdown words

check: skill markdown words

# The skill and AGENTS.md against the Agent Skills standard.
skill:
	npx -y $(AGNIX) --strict .

# Markdown, and links between the files.
markdown:
	uvx -q $(RUMDL) check .

# The skill's word budget, its frontmatter left out.
words:
	@awk -v max=$(WORDS) '/^---$$/ && f < 2 { f++; next } f == 2 { n += NF } \
		END { print "$(SKILL): " n+0 " words of " max; exit !(n > 0 && n <= max) }' $(SKILL)
