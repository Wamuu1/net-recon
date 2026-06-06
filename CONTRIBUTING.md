# Contributing

Thanks for helping improve `net-recon`.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[capture,dev]"
pytest
```

## Guidelines

- Keep passive monitoring behavior clear and documented.
- Add or update tests for topology model changes.
- Avoid adding active scanning features without labeling them clearly.
- Keep examples focused on authorized lab or owned networks.
