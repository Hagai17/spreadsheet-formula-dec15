import os

TEXT = """The unpaid-invoice finder (Google Sheets)

When: invoices in A:B, paid invoice IDs in D, and 2,000 rows to tick off by eye. Paste in F2 instead; it re-checks itself every time you add rows:

=IFERROR(FILTER(A2:B,ISNA(MATCH(A2:A,D2:D,0)),A2:A<>""),"All paid")

Example (result spills from F2):
A        B    D        F        G
INV-101  250  INV-101  INV-102  480
INV-102  480  INV-103  INV-104  960
INV-103  125
INV-104  960
Still owed: 480 + 960 = 1,440. An hour of ticking off becomes one paste.

Error checklist:
- Paid invoice still shows: IDs must match exactly. Text "0102" never matches number 102; a trailing space also breaks it. Format both ID columns alike, strip stray spaces.
- Header row in the result: ranges must start at row 2, not row 1.
- #REF!: cells below/right of F2 block the spill. Clear F:G first.
- Everything shows unpaid: D is empty, or holds amounts, not paid IDs. Blank invoice rows are skipped automatically.
"""

d = "/output" if os.path.isdir("/output") else "."
with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
