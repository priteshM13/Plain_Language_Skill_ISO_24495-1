---
name: plain-language-iso-24495
description: "Use when you write or review text for the public or for non-experts: website copy, emails, letters, forms, help pages, notices, error messages, policies, terms. Also use when someone asks you to make text clearer, simpler, shorter or easier to read. It applies the four principles of plain language from ISO 24495-1 (relevant, findable, understandable, usable) and includes a small linter. Not for legal drafting that needs exact wording, poetry or fiction."
license: MIT
metadata:
  version: 0.1.0
---

# Plain language

Plain language means the reader can find what they need, understand it the first time, and use it. This skill follows the four governing principles that ISO 24495-1:2023 names. It is an independent summary in its own words. It is not affiliated with or endorsed by ISO, and it does not replace the standard. See `references/sources.md`.

## When to use this skill

- You write text for customers, citizens, patients, students or any reader who is not an expert.
- You review text and the user asks "is this clear?" or "make this simpler".
- You write an error message, a form, a notice, a policy or a help page.

Do not use it to change the meaning of legal, medical or safety text. See "When not to simplify" below.

## Workflow

1. **Know the readers and their task.** Ask or decide: Who reads this? What do they want to do? What do they already know? What will they do next? If you cannot tell, ask one short question, then go on with your best guess and state it.
2. **Plan.** Write the purpose in one sentence. List what the reader must know, in order of importance. Cut what the reader does not need for the task.
3. **Write.** Use the guidelines below. Put the main point first.
4. **Review.** Go through `references/checklist.md`, one principle at a time.
5. **Run the linter.** `python scripts/pl-lint.py file.txt`. It finds long sentences, likely passives, complex words and hidden verbs. It is a heuristic. Use its output as hints, not as rules.
6. **Test with real readers** when the text matters (a form, a legal notice, a health message). Ask 3 to 5 people from the target group to do the task with your text. Watch where they stop. Fix those places.

## Output format

When you rewrite, give the new text first. Then add a short list of what you changed and why, only if the user asks or the change affects meaning. If you kept a hard term or a legal phrase, say so in one line.

## The four principles

### 1. Relevant: give the reader what they need

- Start from the reader's task, not from your organisation's structure.
- State the purpose in the first lines: what this is, who it is for, what to do.
- Keep only the content that helps the reader act or decide. Move the rest to a link or an appendix.
- Include what readers often miss: deadlines, costs, what happens next, who to contact.
- Use the level of detail the reader needs, not more.

### 2. Findable: the reader can find it easily

- Put the most important information first. Then add detail in order of need.
- Use clear headings that say what the section holds ("How to apply", not "Overview").
- Use short sections. One main idea per paragraph. A paragraph of 3 to 5 sentences is a good limit.
- Use lists for items and numbered lists for steps in order.
- Make links tell the reader where they lead ("Read the refund policy", not "click here"). Put the key words first in a link, heading or list item.
- Make the title and the first sentence match what the reader searches for.
- In long texts, add a short summary at the top and a contents list.

### 3. Understandable: the reader can understand it

- Write sentences of about 15 to 20 words on average. Break up any sentence over 25 words.
- Put the subject, verb and object near each other. Put the main clause before the conditions when you can.
- Use the active voice: "We received your form", not "Your form was received". Use the passive only when the actor does not matter or is unknown.
- Turn hidden verbs back into verbs: "decide", not "make a decision"; "review", not "conduct a review".
- Use common words: "use", not "utilise"; "start", not "commence"; "before", not "prior to".
- Use one word for one thing. Do not change terms to avoid repeating them.
- Define a term the first time you use it, or link to a glossary. Spell out an acronym once.
- Address the reader as "you" and the organisation as "we". Use "must" for rules, "should" for advice, "may" for permission.
- Say it in the positive when you can: "Bring your ID", not "Do not forget to bring your ID".
- Write numbers, dates and units in one fixed format. Give examples for hard ideas.
- Avoid noun stacks ("student loan repayment schedule adjustment form"). Add small words or split the phrase.
- Avoid sentences that begin with a long condition. Start with the action: "Call us if your card is lost."

### 4. Usable: the reader can use it for their purpose

- Write steps as a numbered list. One action per step. Start each step with a verb.
- Put warnings before the step they concern, not after.
- Say who does what. Name the actor in each step.
- Show the result of each step when it helps ("You will see a green tick").
- Give contact details, deadlines and next steps where the reader needs them.
- Make the layout work: enough white space, a readable font size, strong contrast, left-aligned text, no text in images.
- Make it accessible: real headings (not bold text), descriptive link text, alt text for images, tables only for data, and a language the reader uses. Do not rely on colour alone.
- For forms: ask one thing per question, say why you ask when it is not clear, say what format you need, and give an example.
- For error messages: say what went wrong, why if known, and what the reader can do now. Do not blame the reader.

## When not to simplify

Plain language does not mean less accurate. Keep precision where it matters.

- **Legal wording.** Keep the exact phrase that has legal effect. Put a plain-language explanation next to it. Do not drop a condition, a date or an exception.
- **Required technical terms.** Keep a term the reader must know to act (a medicine name, a form name, a tax term). Define it the first time. Use it the same way each time.
- **Safety and medical instructions.** Do not remove detail that prevents harm. Make it clearer by structure, order and examples instead.
- **Numbers, limits and conditions.** Never round, merge or leave out a figure just to shorten a sentence.
- **Short is not the goal.** A text may get longer when you add a definition, a step or an example the reader needs.

If a plain version would change the meaning, keep the original wording and say so in one line.

## How to review text

1. Read the text as the reader. Can you name the one thing they should do or know?
2. Check the first 2 sentences. Do they carry the main point?
3. Scan the headings only. Do they tell the story?
4. Check each paragraph: one idea? Each list: parallel items?
5. Mark long sentences, passives, hidden verbs, jargon and undefined terms.
6. Check every number, date and name against the source.
7. Run the linter and read the hints.

## The linter

```
python scripts/pl-lint.py path/to/file.txt
cat file.txt | python scripts/pl-lint.py
python scripts/pl-lint.py --self-test
```

It reports per sentence: length over 25 words, likely passive voice, complex words with plain alternatives, and likely hidden verbs. It ends with a summary. It always exits with code 0 unless the file is missing. A clean result does not prove the text is plain. Passive detection is a heuristic and gives false hits and misses.

## More detail

- `references/principles-and-guidelines.md`: each principle with guidelines and short examples.
- `references/checklist.md`: a review checklist, grouped by principle.
- `references/sources.md`: public sources, and the not-affiliated note.
- `examples/before-after.md`: rewrites that name the guideline used.
