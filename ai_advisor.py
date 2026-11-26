
import re


def get_security_advice(password):

    advice = []
    risk = 0

    if len(password) < 12:
        advice.append("Increase password length to at least 12 characters.")
        risk += 2

    if password.isalpha():
        advice.append("Add numbers and special characters.")
        risk += 2

    if password.isdigit():
        advice.append("Avoid using only numbers.")
        risk += 3

    if password.islower() or password.isupper():
        advice.append("Use a mixture of uppercase and lowercase letters.")
        risk += 1

    if not re.search(r"[0-9]", password):
        advice.append("Include numbers to improve character diversity.")
        risk += 1

    if not re.search(r"[^A-Za-z0-9]", password):
        advice.append("Include special symbols such as @, # or !.")
        risk += 1

    if re.search(r"(.)\1{2,}", password):
        advice.append("Avoid repeating the same character.")
        risk += 2

    if re.search(r"1234|abcd|qwerty", password.lower()):
        advice.append("Avoid predictable sequences.")
        risk += 3

    if not advice:
        advice.append("Your password has a good structure. Keep it unique.")

    if risk >= 6:
        level = "High Risk"
    elif risk >= 3:
        level = "Medium Risk"
    else:
        level = "Low Risk"

    return {
        "risk": level,
        "score": risk,
        "advice": advice
    }


if __name__ == "__main__":

    password = input("Enter password for security advice: ")

    result = get_security_advice(password)

    print("\nSECURITY ADVISOR")
    print("----------------------")
    print("Risk Level:", result["risk"])

    for item in result["advice"]:
        print("-", item)
