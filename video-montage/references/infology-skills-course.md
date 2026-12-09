# Infology — «احترف الـ Skills | كورس كامل من الصفر مجانًا» (notes, 2026-12-09)

Source: https://www.youtube.com/watch?v=EFs4NTDPuxQ — Infology channel, Mohamed Hamed, ~44 min, Arabic, beginner/practical. (YouTube blocked direct download with a bot check; notes cross-checked against the EDUMOOCS Arabic guide that documents this exact course: https://edumoocs.com/4165/)

## What the course teaches

1. **Skill vs prompt:** a prompt is pasted every time and results drift; a Skill is instructions written ONCE in a file the agent re-reads whenever the task matches — consistency is the whole point. Rule of thumb from the guide: if you repeat the same prompt more than twice, it should become a Skill.
2. **Anatomy of SKILL.md:** YAML frontmatter (`name` + `description`) + Markdown body. **The description is the most important part** — it decides whether the agent picks the skill at all; it must say WHAT the task is and WHEN to use it, precisely and briefly (Claude.ai caps uploaded descriptions ~200 chars).
3. **Body structure that works:** required inputs (ask one short question if one is missing) → rules → output structure → a final self-check checklist before delivery. Mark anything unverified instead of inventing it.
4. **Side folders (progressive disclosure):** keep SKILL.md lean; long references go in `references/`, templates/images in `assets/`, runnable helpers in `scripts/`. The agent loads details only when needed.
5. **Three ways to build a skill:** (a) Skill Creator — the built-in helper interviews you (goal, when used, output shape) and drafts the file; (b) write it manually (folder with lowercase-hyphen name, zip the skill folder itself, upload); (c) **from a reference image or video** — analyse a design/video you like, extract its visual style (colours, fonts, layout, rhythm) and write THAT as a skill. (Only extract styles you own or are licensed to use.)
6. **Invocation:** automatic (the description matches the request) or explicit by name/slash. If a skill doesn't trigger, the cause is usually a vague description or a wrong file path.
7. **Finding ready skills:** GitHub repos and skills.sh save time — **but a skill can contain executable scripts and instructions that steer the agent**, so: read the whole SKILL.md before using it, inspect any `scripts/` code and never run code you don't understand, prefer known sources (stars, activity, recent updates), test in an environment without sensitive data, never upload secrets alongside an unreviewed skill.
8. **Portability:** Agent Skills is an open standard — the same SKILL.md can be carried to Gemini (slash invocation) and ChatGPT (@ mention), with small adjustments; availability varies by plan.
9. **Creator skill ideas from the course/guide:** pre-publish reviewer, article→post converter, short-video outline (hook in first 5 s + 3 points + CTA), visual-identity skill, customer-reply templates. Start with ONE skill, test it, improve it — iteration beats building many at once.
10. **Skills vs Projects:** Projects = one project's files+instructions; Skills = reusable procedures across projects. Use both together.

## How it was applied here (2026-12-09)

- This skill's frontmatter description rewritten to the course standard (what + when, one breath).
- An **operating contract** (inputs → build order → output → final checklist) added at the top of SKILL.md.
- `references/` folder created (this file is its first entry); `scripts/validate_video.py` bundled — the course's "skills may carry scripts" idea turned into our pre-delivery validator (dimensions, fps, duration, audio presence, loudness, true peak).
- The course's reference-video method is exactly how the Seif stage and the paper-explainer style entered this skill — now named as a deliberate method.
- Safety rule adopted verbatim in spirit: third-party skills are read as text and mined for rules; their code is never executed unreviewed (consistent with how the GitHub montage repos were handled on 2026-12-08).
