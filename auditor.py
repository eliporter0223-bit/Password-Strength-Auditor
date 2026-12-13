import re
import hashlib
import requests

common_passwords = [
    "password",
    "password123",
    "123456",
    "qwerty",
    "admin",
    "admin123"
]

def check_password(password):
    score = 0
    results = {}

    results["length"] = len(password) >= 12
    results["uppercase"] = bool(re.search(r"[A-Z]", password))
    results["lowercase"] = bool(re.search(r"[a-z]", password))
    results["number"] = bool(re.search(r"[0-9]", password))
    results["special"] = bool(re.search(r"[^A-Za-z0-9]", password))

    for passed in results.values():
        if passed:
            score += 1

    return results, score

def check_breach_count(password):
    sha1_password = hashlib.sha1(
        password.encode("utf-8")
    ).hexdigest().upper()

    prefix = sha1_password[:5]
    suffix = sha1_password[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

    except requests.RequestException:
        return None

    for line in response.text.splitlines():
        returned_suffix, count = line.split(":")

        if returned_suffix == suffix:
            return int(count)

    return 0

def estimate_resistance(password):
    length = len(password)

    if length < 8:
        return "Very Low"

    elif length < 12:
        return "Low"

    elif length < 16:
        return "Medium"

    else:
        return "High"

def has_obvious_pattern(password):
    password = password.lower()

    patterns = [
        "1234",
        "abcd",
        "qwerty",
        "aaaa",
        "1111",
        "password"
    ]

    for pattern in patterns:
        if pattern in password:
            return True

    return False