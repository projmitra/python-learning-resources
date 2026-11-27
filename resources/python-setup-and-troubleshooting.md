# Python Environment Setup & Troubleshooting Guide

## Recommended Installation
1. Install standard **Python 3.10+** from [python.org](https://www.python.org/downloads/).
2. Confirm installation via terminal:
   ```bash
   python --version
   pip --version
   ```

## Virtual Environment Best Practices
Always isolate dependencies per project:
```bash
python -m venv venv
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate
```

## Common Pip & Dependency Fixes
- Upgrade pip: `python -m pip install --upgrade pip`
- Resolve SSL certificate errors: Ensure system time is accurate and certificates are up to date.
