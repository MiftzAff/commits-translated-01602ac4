"""
The whole shift at Commits Translated, written to /output/entry.txt.

Five commit titles rewritten as customer bullets under New, Improved
and Fixed. The Shift Lead asked for screenshot flags in words, not
brackets; the second version named each screenshot, and scored
86 out of 100.
"""

import os

ENTRY_LINES = [
    "Commits Translated, which sells: Customer-facing release notes rewritten from your raw commit list.",
    "The job: Rewrite 5 commit titles as customer bullets (New/Improved/Fixed), flag needing a screenshot: fix: sync race; feat: dark mode; perf: index users; fix: onboarding typo; feat: PDF export.…",
    "The work: New / - Dark mode: a darker screen that's easier on the eyes at night. [screenshot] / - PDF…",
    "The Shift Lead, 72 out of 100: Two bullets end in [screenshot], which reads like a blank to fill. Write in words that a screenshot is needed, so the flag is clear to whoever publishes it.",
    "The work again: New / - Dark mode: a darker screen that's easier on the eyes at night. (Screenshot needed: the same screen, light and dark.) / - PDF export: save any page as a PDF to share or print. (Screenshot needed: a…",
    "The Shift Lead, 86 out of 100, good work: Screenshot flags now say what is needed, and all five commits are covered in plain words. You start on the next shift.",
]

ENTRY = "\n".join(ENTRY_LINES)
ENTRY_CHARS = len(ENTRY)
ENTRY_LIMIT = 1000


def write_entry():
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


def main():
    if ENTRY_CHARS > ENTRY_LIMIT:
        raise ValueError(f"entry is {ENTRY_CHARS} chars, over the {ENTRY_LIMIT} limit")
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
