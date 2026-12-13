from auditor import check_password, check_breach_count, estimate_resistance, has_obvious_pattern
from getpass import getpass


password = getpass("Enter a password to audit: ")

results, score = check_password(password)
breach_count = check_breach_count(password)
resistance = estimate_resistance(password)
pattern_found = has_obvious_pattern(password)

if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Moderate"
else:
    strength = "Strong"

print("\nPASSWORD AUDIT RESULTS")
print("----------------------")

print(f"Length: {'PASS' if results['length'] else 'FAIL'}")
print(f"Uppercase: {'PASS' if results['uppercase'] else 'FAIL'}")
print(f"Lowercase: {'PASS' if results['lowercase'] else 'FAIL'}")
print(f"Number: {'PASS' if results['number'] else 'FAIL'}")
print(f"Special Character: {'PASS' if results['special'] else 'FAIL'}")

if breach_count is None:
    print("Breach Check: Unable to connect")

elif breach_count > 0:
    print("Breached Password: FAIL")
    print(f"Seen in breaches: {breach_count} times")

else:
    print("Breached Password: PASS")
    print("Seen in breaches: 0 times")

if pattern_found:
    print("Obvious Pattern: FAIL")
else:
    print("Obvious Pattern: PASS")

print(f"\nScore: {score}/5")
print(f"Strength: {strength}")
print(f"Crack Resistance: {resistance}")

if breach_count is None:
    recommendation = "The breach check could not be completed. Try again later."

elif breach_count > 0:
    recommendation = "Do not use this password. It has appeared in known data breaches."

elif pattern_found:
    recommendation = "Avoid obvious or repeated patterns and make the password less predictable."

elif strength == "Weak":
    recommendation = "This password is too weak. Make it longer and more complex."

elif strength == "Moderate":
    recommendation = "This password is decent, but it could still be stronger."

else:
    recommendation = "This password is strong. Make sure it is unique to one account."

print(f"Recommendation: {recommendation}")

