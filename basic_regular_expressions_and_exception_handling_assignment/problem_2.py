import re


def starts_with_capital(text):
    if re.match(r"^[A-Z]", text):
        print("Starts with a capital letter.")
        return True
    print("Does not start with a capital letter.")
    return False

