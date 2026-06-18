---
name: humanizer
description: Run a humanizer pass on a drafted blog post or article body before it goes through the content-engine audit. Strips AI "tells" (em-dash overuse, curly quotes, emoji, slop phrases, robotic heading case) so the piece reads like a person wrote it. Use after drafting and before the 9-criterion audit.
---

# Humanizer

A mechanical + judgment pass over a draft article body. Run this after the
draft is written and before the independent audit. It does not rewrite the
piece — it flags and fixes surface-level AI tells, then asks you to make
one pass for sentence rhythm.

## What to check, in order

1. **Em/en dash overuse** — `—` and `–` used as a substitute for commas,
   periods, or "and". A sentence or two with a dash is fine; a draft with
   one in every paragraph reads as AI-generated. Rewrite with a period,
   comma, or restructured sentence instead.

2. **Curly/smart quotes and apostrophes** — `’ ‘ " "` vs straight `' "`.
   Pick one convention and apply it consistently across the whole piece
   (match whatever the surrounding site content already uses).

3. **Emoji** — remove. None belong in a Saint Toba blog post.

4. **AI slop phrases** — flag and rewrite any of these (non-exhaustive,
   extend as new ones show up):
   - "in today's fast-paced world", "in the realm of", "navigate the
     complexities of", "let's dive in", "it's important to note that",
     "in conclusion", "furthermore", "moreover" (as a paragraph opener),
     "delve", "tapestry", "game-changer", "unlock the power of",
     "elevate your", "seamless", "robust solution", "leverage", "boasts",
     "stands as a testament to", "whether you're X or Y", "at the end of
     the day", "when it comes to X, Y is key".
   - If a sentence only works because of one of these phrases, rewrite the
     sentence, don't just swap the phrase.

5. **Heading case** — house style is lowercase h2/h3 (see existing
   published posts). Title Case or ALL CAPS headings are a tell — fix them.

6. **Sentence rhythm** — read the piece once start to finish. Real writing
   varies sentence length and doesn't lock into a "topic sentence +
   three supporting clauses" pattern in every paragraph. If three
   paragraphs in a row have the same shape, vary one.

## How to run it

Use the bundled `scan.py` for the mechanical checks (1–4), then do 5–6
by reading the piece directly:

```
python3 .claude/skills/humanizer/scan.py path/to/draft.html
```

It prints line-numbered hits for dashes, curly quotes, emoji, and slop
phrases. Fix each hit in the source file, then re-run until it reports
clean. Log in the content-engine record whether the pass found anything
(or that the draft was already clean) — don't skip the log entry just
because there was nothing to fix.
