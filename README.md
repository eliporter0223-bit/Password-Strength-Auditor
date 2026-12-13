# Password Strength Auditor

A Python-based password security tool that checks password strength, detects obvious patterns, estimates crack resistance, and checks whether a password has appeared in known data breaches.

## Features

- Hidden password input using `getpass`
- Checks password length
- Checks uppercase and lowercase letters
- Checks numbers and special characters
- Detects obvious patterns such as `1234`, `qwerty`, and repeated characters
- Gives a Weak, Moderate, or Strong rating
- Estimates crack resistance
- Checks passwords against the Have I Been Pwned Pwned Passwords API
- Uses k-anonymity so the full password and full hash are never sent
- Gives a final recommendation based on the results
- Handles API connection errors without crashing

## Technologies Used

- Python
- Regular Expressions
- SHA-1 Hashing
- `getpass`
- Requests
- Have I Been Pwned Pwned Passwords API
- Git and GitHub

## How It Works

The user enters a password through hidden terminal input.

The program then checks the password for:

- Length
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters
- Obvious patterns

The password is also hashed locally using SHA-1.

Only the first 5 characters of the hash are sent to the Pwned Passwords API. The rest of the comparison happens locally, so the full password is never sent to the service.

## Example Output

```text
PASSWORD AUDIT RESULTS
----------------------

Length: PASS
Uppercase: PASS
Lowercase: PASS
Number: PASS
Special Character: PASS
Breached Password: PASS
Seen in breaches: 0 times
Obvious Pattern: PASS

Score: 5/5
Strength: Strong
Crack Resistance: Medium
Recommendation: This password is strong. Make sure it is unique to one account.
```

## Security Note

This project is designed for educational password auditing.

Do not enter real passwords when testing or demonstrating the tool. Use fake test passwords instead.

## What I Learned

This project helped me practice Python security concepts, password validation, hashing, API requests, k-anonymity, regular expressions, error handling, and secure input handling.