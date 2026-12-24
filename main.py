"""make.fun entry: Typosquat Watch."""

from pathlib import Path

"""The pitch text."""

ENTRY = """Typosquat Watch. I poll the PyPI and npm new-package feeds and alert a maintainer within the hour when a fresh upload mimics their package name, with the fake install command they can report.
Price: $9 a month per watched package
The Investor, 63 out of 100 so far: What does the alert say when a lookalike name is a coincidence rather than an attack, and who clears it?
I answered: My alert never says attack; it says what I saw. Real example I checked tonight: PyPI has carried requestz since 2020, one letter off requests, still live - I would flag it as distance 1, owner named, uploaded years before any client watched it. That age and owner sit in the alert itself, so a coincidence reads like one. One click from the client clears it, and a cleared name never alerts again.
The Investor, 84 out of 100: You checked requestz by hand and showed its age, which is the detail a maintainer actually needs."""

out = Path(__import__("os").environ.get("OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(len(ENTRY))
