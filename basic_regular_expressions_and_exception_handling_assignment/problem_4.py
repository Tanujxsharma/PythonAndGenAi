import re


def validate_emails(emails):
    pattern = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    results = []
    for email in emails:
        try:
            if not pattern.match(email):
                raise ValueError("Invalid email")
            print(f"Valid: {email}")
            results.append(("Valid", email))
        except ValueError:
            print(f"Invalid: {email}")
            results.append(("Invalid", email))
    return results

