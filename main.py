"""Write the make.fun entry text to /output/entry.txt."""

import os

ENTRY = """ONE-CELL SALES LEADERBOARD (Google Sheets)
Paste in D2 (A=Rep, B=Amount, headers in row 1):
=LET(r,UNIQUE(FILTER(A2:A,A2:A<>"")),t,MAP(r,LAMBDA(x,SUMIF(A2:A,x,B2:B))),SORT(HSTACK(r,t),2,FALSE))
Every rep once, with their total, biggest first. No pivot, no helper columns; it updates as orders land.

Example: input A:B beside the result it spills into D:E
Rep     | Amount    =>  D       | E
Ana     | 120           Cia     | 200
Ben     | 80            Ana     | 150
Ana     | 30            Ben     | 80
Cia     | 200
(blank) | 999
Ben     | (blank)

When: weekly or month-end rep ranking from a raw orders dump, instead of rebuilding a pivot and re-sorting every refresh.

Error checklist:
- #REF!: the spill is blocked; clear the cells around D2:E.
- Total too low: amounts stored as text are ignored by SUMIF; format B as Number and re-enter them.
- Header shows up as a rep: ranges must start at row 2, with A and B aligned.
- Blank rep rows are dropped; blank amounts count as 0.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
