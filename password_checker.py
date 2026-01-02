"""Password strength checker CLI.

Run: python password_checker.py
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import List


@dataclass
class PasswordFeedback:
    score: int  # 0-4
    verdict: str
    reasons: List[str]
    suggestions: List[str]


LOWER_RE = re.compile(r"[a-z]")
UPPER_RE = re.compile(r"[A-Z]")
DIGIT_RE = re.compile(r"\d")
SPECIAL_RE = re.compile(r"[^A-Za-z0-9]")


def assess_password(pw: str) -> PasswordFeedback:
    reasons: List[str] = []
    suggestions: List[str] = []

    length = len(pw)
    has_lower = bool(LOWER_RE.search(pw))
    has_upper = bool(UPPER_RE.search(pw))
    has_digit = bool(DIGIT_RE.search(pw))
    has_special = bool(SPECIAL_RE.search(pw))

    # Base score from criteria met
    met = sum([has_lower, has_upper, has_digit, has_special])

    # Length scoring tiers
    if length >= 16:
        length_score = 2
    elif length >= 12:
        length_score = 1
    elif length >= 8:
        length_score = 0
    else:
        length_score = -1

    raw_score = met + length_score

    # Clamp to 0-4
    score = max(0, min(4, raw_score))

    if length < 8:
        reasons.append("Too short (use at least 8 characters; 12-16 is better)")
        suggestions.append("Increase length to 12-16+ characters")
    elif length < 12:
        suggestions.append("Increase length to 12-16+ characters")
    elif length < 16:
        suggestions.append("Consider 16+ characters for strong security")

    if not has_lower:
        reasons.append("Missing lowercase letters")
        suggestions.append("Add lowercase letters")
    if not has_upper:
        reasons.append("Missing uppercase letters")
        suggestions.append("Add uppercase letters")
    if not has_digit:
        reasons.append("Missing numbers")
        suggestions.append("Add numbers")
    if not has_special:
        reasons.append("Missing special characters")
        suggestions.append("Add symbols like !@#%")

    if score >= 4:
        verdict = "Very strong"
    elif score == 3:
        verdict = "Strong"
    elif score == 2:
        verdict = "Fair"
    elif score == 1:
        verdict = "Weak"
    else:
        verdict = "Very weak"

    return PasswordFeedback(score=score, verdict=verdict, reasons=reasons, suggestions=suggestions)


def prompt_user() -> None:
    print("Password Strength Checker")
    pw = input("Enter a password to assess: ")
    feedback = assess_password(pw)

    print(f"\nScore: {feedback.score}/4 — {feedback.verdict}")
    if feedback.reasons:
        print("Issues:")
        for r in feedback.reasons:
            print(f" - {r}")
    if feedback.suggestions:
        print("Suggestions:")
        # De-duplicate suggestions while preserving order
        seen = set()
        for s in feedback.suggestions:
            if s not in seen:
                seen.add(s)
                print(f" - {s}")
    if not feedback.reasons and not feedback.suggestions:
        print("Looks good!")


if __name__ == "__main__":
    prompt_user()
