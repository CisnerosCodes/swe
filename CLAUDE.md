# CSCI 4316 Software Engineering I - Fall 2026

Coursework repo for Dr. Young Lee's CSCI 4316 at Texas A&M University-San Antonio.
Student: Adrian Cisneros.

## Source of truth

`docs/CSCI_4316_Syllabus_FA26.pdf` is the authority for all course requirements.
Consult it before answering questions about policy, grading, or deadlines, and
prefer it over assumptions unless the user says otherwise.

## MANDATORY: cite AI assistance on every deliverable

The syllabus AI Policy permits AI tools but requires attribution:

> "students must cite any AI-generated material that informed their work (this
> includes in-text citations and/or use of quotations, and in your reference
> list). Using an AI tool to generate content without proper attribution
> qualifies as academic dishonesty."

A prior submission lost points for missing this. Therefore, for **every** file
produced or substantially modified with AI help:

1. Put an **AI Use Disclosure** header comment at the top of each source file,
   naming the model and what it contributed.
2. Add an **AI Use Disclosure** section and a **References** section to the
   assignment's README (or the document being submitted).
3. Use this reference entry:
   `Anthropic. (2026). Claude (Opus 5) [Large language model]. https://claude.ai`
4. State the author's own contribution honestly - do not overstate review work
   that did not happen.

Do this without being asked. Never hand over a deliverable uncited.

## Assignment conventions

- One directory per assignment, e.g. `inclass-activity-1/`.
- Each assignment directory has a `README.md` covering purpose, how to run,
  results, AI disclosure, and references.
- Tests must be run and their real output reported before anything is called done.
- Syllabus also requires that assignments show intermediate work, not just
  final answers.

## Environment

- Python 3.13, `pytest` 9.1.1, `pytest-mock` 3.15.1.
- Run tests from inside the assignment directory:
  `python -m pytest GradeCalculatorTest.py -v`
