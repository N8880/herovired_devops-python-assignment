"""
Q3: Login Authentication System
Validates username and password based on security rules.
"""

def validate_login(username, password):
    # Validation 1: username length must be at least 5 characters
    if len(username) < 5:
        print("Error: Username must be at least 5 characters")
        return False

    # Validation 2: password length must be at least 8 characters
    if len(password) < 8:
        print("Error: Password must be at least 8 characters")
        return False

    # Validation 3: password must contain at least one digit
    has_digit = False
    for char in password:
        if char.isdigit():
            has_digit = True
            break

    if not has_digit:
        print("Error: Password must contain at least one digit")
        return False

    # All validations passed
    print("Login successful")
    return True


if __name__ == "__main__":
    uname = input("Enter username: ")
    pwd = input("Enter password: ")
    validate_login(uname, pwd)
