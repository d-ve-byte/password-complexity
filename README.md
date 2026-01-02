# Password Complexity Checker

CLI tool that rates password strength and provides actionable suggestions.

## Criteria
- Length tiers: <8 (too short), 8-11, 12-15, 16+ (best)
- Character variety: lowercase, uppercase, digits, special characters
- Score range: 0-4 → Very weak, Weak, Fair, Strong, Very strong

## Usage
```pwsh
cd "c:\Users\davix\Music\ATLAS\Internship project\password complexity checker"
python password_checker.py
```
Enter a password when prompted; you’ll see a score, verdict, issues, and suggestions.

## Notes
- Suggestions are de-duplicated and ordered.
- Special characters are any non-alphanumeric characters.
