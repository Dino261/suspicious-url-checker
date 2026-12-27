# Suspicious URL Checker

A beginner-friendly Python script that checks a URL for common phishing red flags and gives it a risk score.

> **Note:** This is a simple heuristic tool for educational purposes. A "no red flags" result does **not** guarantee a URL is safe. Always use common sense and official security tools before entering credentials.

## How it works

The script checks 5 common warning signs and adds 1 point for each one found:

| Check | Points |
|---|---|
| URL is longer than 75 characters | 1 |
| Contains an `@` symbol | 1 |
| Hostname is a raw IP address | 1 |
| More than 3 dots (too many subdomains) | 1 |
| Contains a suspicious keyword (`login`, `verify`, `secure`, `account`, `update`, `banking`) | 1 |

Total risk score out of 5:

- **0–2 points → No obvious red flags (not a guarantee)**
- **3–5 points → Suspicious**

## How to run

```bash
python url_checker.py
