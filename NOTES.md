# Teaching notes

## Preferences (stated by the learner)
- Wants **two formats per week**: an *interactive* lesson with diagrams, and an *audio-friendly* knowledge list to use with Claude (voice mode). Keep both in sync when content changes.
- Goal framing from AGENTS.md: pass the exam without cheating; clear formulas, structured notes, good Python tools, and learning directives.

## Workspace conventions
- Lessons: `lessons/000N-week-N-*.html`, one per course week (the learner asked for per-week synthesis rather than micro-lessons). Each lesson has: a concept map with recall mode, widgets, a quiz, and a primary-source callout.
- Audio guides: `audio/week-N-*.md`, written to be pasted whole into Claude. They contain an examiner brief, the must-know list, numbers and formulas in words, and the exam questions with answer keys.
- Shared components in `assets/`: `course.css`, `concept-map.js`, `quiz.js` (MC options must have equal word counts, with the correct position varied), `widgets.js` (formula sliders), `bio.js` (codon table, ORFs, peptide mass/charge/HP, mutation lab).
- Reference: `reference/course-map.html` (hub + spaced plan), `reference/formula-sheet.html`.
- Slide citations use PDF page numbers (`#page=N`), except week 3, which is a .pptx cited by slide number.

## Working notes
- Week 5 and 6 personal notes (`course_material/notes/bio-notes`) are nearly empty, and there are no notebooks for weeks 4 and 6. These are the likely weakest areas, so prioritise them in mixed quizzes.
- No glossary yet: per the format, terms are added only once the learner has shown understanding.
- Next session: ask for the exam date and the allowed aids, then schedule the spaced reviews. Ask which week felt hardest after doing the quizzes.
