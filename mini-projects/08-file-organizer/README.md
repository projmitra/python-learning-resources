# Safe File Organizer with Dry-Run

Defensive filesystem organizer sorting files by extension with dry-run audit mode.

## 🚀 How to Run
Execute directly with Python:
```bash
python main.py
```

## 🏗️ Architecture & Features
- Self-contained, zero-dependency Python 3 implementation.
- Safe non-destructive default: Evaluates file categories and plans actions in `--dry-run` simulation mode without performing physical file moves or filesystem alterations.
- Rules-based file extension mapping (`documents`, `images`, `code`, `data`, and `miscellaneous`).
