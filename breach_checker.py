
import hashlib
import requests


def check_password_breach(password):

    sha1_hash = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    prefix = sha1_hash[:5]
    suffix = sha1_hash[5:]

    url = (
        "https://api.pwnedpasswords.com/range/"
        + prefix
    )

    headers = {
        "Add-Padding": "true"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        for line in response.text.splitlines():

            hash_suffix, count = line.split(":")

            if hash_suffix == suffix:
                return {
                    "breached": True,
                    "count": int(count),
                    "message": "Password found in known data breaches!"
                }

        return {
            "breached": False,
            "count": 0,
            "message": "No match found in the checked breach database."
        }

    except requests.RequestException:
        return {
            "breached": None,
            "count": 0,
            "message": "Unable to connect to breach checker."
        }


if __name__ == "__main__":

    password = input("Enter password to check: ")

    result = check_password_breach(password)

    print("\nBreach Check Result:")
    print(result["message"])

    if result["breached"] is True:
        print("Exposure count:", result["count"])
    elif result["breached"] is False:
        print("Exposure count: 0")
