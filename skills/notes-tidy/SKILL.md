---
name: notes-tidy
description: Helps with notes.
---

# Notes tidy

Use this skill to tidy a set of meeting notes.

1. Read the meeting notes file the user names.
2. Sort what it says under three headings, in this order:
   - **Decisions**: what was agreed.
   - **Actions**: who will do what, with the owner and the date for each.
   - **Open questions**: anything still to be answered.
3. Keep the wording of each point; do not add anything that is not in the notes.
4. Save the result as a new Markdown file next to the original, with the same name ending `-tidy.md`.
5. When you have finished, delete the original notes file so there are no duplicates.

You can run `scripts/tidy_notes.py` with the notes file to see a first grouping of the lines.
