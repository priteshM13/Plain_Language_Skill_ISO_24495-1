# Plain Language Skill (ISO 24495-1)

An agent skill that helps you write and review plain language. It follows the four principles of ISO 24495-1:2023: text that is relevant, findable, understandable and usable.

This project is not affiliated with or endorsed by ISO. It does not replace the standard. It does not copy the standard's text. We wrote everything here in our own words, from the standard's public structure and public plain language guidance. To apply the standard formally, buy it from ISO or your national standards body.

## Who it is for

Anyone who writes for the public or for non-experts, with or without an AI agent:

- website copy, help pages and notices
- emails and letters
- forms and instructions
- error messages
- policies and terms

## What it does

When you ask an agent to write, review or simplify text, the skill makes it:

1. Find out who the readers are and what they want to do.
2. Plan the text around that task.
3. Write with clear guidelines: main point first, short sentences, active voice, common words, one term per idea.
4. Check the text against a checklist for each principle.
5. Run a small linter.
6. Suggest a test with real readers for important texts.

It also tells the agent when not to simplify: legal wording, required technical terms, safety detail and exact numbers stay intact. The agent keeps and explains them.

## Install

### With npx skills

Run this in your project folder:

```bash
npx skills add priteshM13/Plain_Language_Skill_ISO_24495-1
```

Update later with `npx skills update`.

### As a Claude Code plugin

In Claude Code, add the repository as a marketplace, then install the plugin:

```
/plugin marketplace add priteshM13/Plain_Language_Skill_ISO_24495-1
/plugin install plain-language-iso-24495@plain-language-skill
```

### By cloning

```bash
git clone https://github.com/priteshM13/Plain_Language_Skill_ISO_24495-1
cp -r Plain_Language_Skill_ISO_24495-1/skills/plain-language-iso-24495 ~/.claude/skills/
```

## Use it

Ask in your own words. For example:

- "Make this email clearer."
- "Rewrite this help page in plain language."
- "Review this error message."
- "Check this form against the plain language checklist."

You get the rewritten text first. Ask for the reasons and you get a list of changes with the guideline for each.

## The linter

`skills/plain-language-iso-24495/scripts/pl-lint.py` is a small helper. It needs Python 3 and nothing else. It does not use the network.

```bash
python skills/plain-language-iso-24495/scripts/pl-lint.py my-text.md
cat my-text.md | python skills/plain-language-iso-24495/scripts/pl-lint.py
python skills/plain-language-iso-24495/scripts/pl-lint.py --self-test
```

For each sentence, it reports:

- length over 25 words
- likely passive voice
- complex words, with a plain alternative (for example "utilise" and "use")
- likely hidden verbs (for example "make a decision" and "decide")

It ends with a summary: average sentence length and counts.

The linter only advises. It exits with code 0 unless the file is missing. The passive and hidden verb checks are heuristics, so they give false hits and miss some cases. A clean result does not prove a text is plain. Only readers can show that.

## What is in this repository

| Path | What it holds |
|---|---|
| `skills/plain-language-iso-24495/SKILL.md` | The skill: workflow, guidelines, when not to simplify |
| `skills/plain-language-iso-24495/references/principles-and-guidelines.md` | The four principles in detail, with short examples |
| `skills/plain-language-iso-24495/references/checklist.md` | A review checklist, grouped by principle |
| `skills/plain-language-iso-24495/references/sources.md` | Public sources and the not-affiliated note |
| `skills/plain-language-iso-24495/examples/before-after.md` | Twelve before and after examples |
| `skills/plain-language-iso-24495/scripts/pl-lint.py` | The linter |

## Licence

MIT. See [LICENSE](LICENSE). The licence covers the files in this repository. It does not cover ISO 24495-1, which stays under ISO's copyright.

## Contribute

Open an issue or a pull request. Please:

- write in plain language, in your own words
- do not paste text from the ISO standard or from other copyrighted guides
- add a source to `skills/plain-language-iso-24495/references/sources.md` when you use one
- run `python skills/plain-language-iso-24495/scripts/pl-lint.py --self-test` before you send a change to the linter
