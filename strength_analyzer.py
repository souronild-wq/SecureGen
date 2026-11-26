
import re
import math

COMMON_PASSWORDS = [
    "password", "123456", "12345678",
    "qwerty", "admin", "password123",
    "123456789", "abc123"
]


def analyze_password(password):
    score = 0
    suggestions = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add special symbols.")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        suggestions.append("Avoid commonly used passwords.")

    if re.search(r"(.)\1{2,}", password):
        score -= 1
        suggestions.append("Avoid repeated characters.")

    if re.search(r"1234|abcd|qwerty", password.lower()):
        score -= 1
        suggestions.append("Avoid predictable sequences.")

    score = max(0, min(score, 6))

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    if not suggestions:
        suggestions.append("Good password structure!")

    return {
        "score": score,
        "strength": strength,
        "suggestions": suggestions
    }


if __name__ == "__main__":
    password = input("Enter password to analyze: ")
    result = analyze_password(password)

    print("\nPassword Strength:", result["strength"])
    print("Security Score:", result["score"], "/ 6")

    for suggestion in result["suggestions"]:
        print("-", suggestion)
