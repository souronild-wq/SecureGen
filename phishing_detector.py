
import re
from urllib.parse import urlparse


def check_url(url):

    suspicious_words = [
        "login", "verify", "secure", "account",
        "update", "bank", "free", "prize",
        "winner", "password"
    ]

    risk_score = 0
    reasons = []

    if not re.match(r"^https?://", url, re.IGNORECASE):
        url = "http://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""

    if not domain:
        return {
            "risk": "Invalid URL",
            "score": 0,
            "reasons": ["Please enter a valid website URL."]
        }

    if parsed.scheme != "https":
        risk_score += 2
        reasons.append("Website does not use HTTPS.")

    if re.match(r"^\d+\.\d+\.\d+\.\d+$", domain):
        risk_score += 3
        reasons.append("Website uses an IP address instead of a domain.")

    if "@" in url:
        risk_score += 3
        reasons.append("URL contains an unusual @ symbol.")

    if len(url) > 100:
        risk_score += 1
        reasons.append("Unusually long URL.")

    if domain.count("-") >= 2:
        risk_score += 1
        reasons.append("Domain contains multiple hyphens.")

    if domain.count(".") >= 3:
        risk_score += 1
        reasons.append("Domain contains many subdomains.")

    for word in suspicious_words:
        if word in domain.lower():
            risk_score += 1
            reasons.append(
                "Suspicious keyword detected: " + word
            )

    if risk_score >= 5:
        risk = "High Risk"
    elif risk_score >= 2:
        risk = "Medium Risk"
    else:
        risk = "Low Risk"

    if not reasons:
        reasons.append("No suspicious patterns detected.")

    return {
        "risk": risk,
        "score": risk_score,
        "reasons": reasons
    }


if __name__ == "__main__":

    url = input("Enter website URL: ")

    result = check_url(url)

    print("\nPHISHING DETECTION RESULT")
    print("------------------------")
    print("Risk Level:", result["risk"])
    print("Risk Score:", result["score"])

    for reason in result["reasons"]:
        print("-", reason)
