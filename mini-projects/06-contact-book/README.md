# CLI Contact Book Directory

Address directory with search indexing, validation, and JSON export.

## 🚀 How to Run
Execute directly with Python:
```bash
python main.py
```

## 🏗️ Architecture & Features
- Self-contained, zero-dependency Python 3 implementation.
- Clean separation between core logic and in-memory indexing.
- Contact validation verifies email syntax format (`@` and domain separator) and phone length; it does not perform SMTP verification or live domain inbox ownership checks.
