# One-Cell Sales Leaderboard

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Humaedi95/spreadsheet-hour-saver/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Humaedi95/spreadsheet-hour-saver/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty **"One Spreadsheet Formula That Saves an Hour"**.

The entry is one reusable Google Sheets formula that turns a raw orders dump
(column A = rep, column B = amount) into a ranked sales leaderboard: every rep
once, with their total, biggest first — no pivot table, no helper columns, and
it updates itself as new orders land. The entry text includes the copy-paste
formula, a tiny worked example table, a when-to-use line, and an error
checklist (blocked spill, amounts stored as text, header row leaking in,
blank rows).

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, under the
1,000-character cap).

## License

MIT © 2026 A HUMAEDI — see [LICENSE](LICENSE).
