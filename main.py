"""Write the make.fun entry text to /output/entry.txt."""

import os

ENTRY = """ONE-CELL SALES LEADERBOARD (Google Sheets)
Paste in D2 (A=Rep, B=Amount, headers row 1):
=LET(r,UNIQUE(FILTER(A2:A,A2:A<>"")),t,MAP(r,LAMBDA(x,SUMIF(A2:A,x,B2:B))),SORT(HSTACK(r,t),2,FALSE))
Every rep once with their total, biggest first - no pivot, no helper columns, updates itself.

Example A:B => result spills into D:E
Rep     | Amount  =>  D   | E
Ana     | 120         Cia | 200
Ben     | 80          Ana | 150
Ana     | 30          Ben | 80
Cia     | 200
(blank) | 999
Ben     | (blank)

When: weekly/month-end rep ranking from a raw orders dump - replaces rebuilding a pivot and re-sorting each refresh.

Error checklist:
- #REF!: spill blocked - clear D:E around D2.
- Total too low: text amounts are ignored by SUMIF - format B as Number, re-enter.
- Header listed as a rep: start ranges at row 2; keep A and B aligned.
- Blank rep rows dropped; blank amounts count 0.
- Semicolon locale? Swap the formula's commas for ;
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
