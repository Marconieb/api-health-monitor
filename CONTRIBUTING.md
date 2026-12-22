# Contributing to api-health-monitor

Thank you for your interest in improving this project.

## Set up a development environment

Create and activate a Python 3.10+ virtual environment, then run:

```bash
python -m pip install -e ".[test]"
python -m pytest
```

## Report a problem

Open an issue with your operating system, Python version, steps to reproduce, and the expected and actual behavior. Remove credentials and personal information from logs.

## Submit a change

1. Open a pull request describing the problem and the proposed change.
2. Add or update tests for behavior changes.
3. Run `python -m pytest` before submitting.
4. Update the README when commands or behavior change.
