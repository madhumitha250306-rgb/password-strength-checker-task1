import re


def check_password_strength(password):
    score = 0
    feedback = []

    # 1. Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append(
            "Consider making your password at least 12 characters long for stronger"
            " security."
        )
    else:
        feedback.append("Password is too short. Use at least 8 characters.")

    # 2. Uppercase letter check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # 3. Lowercase letter check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # 4. Number check
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    # 5. Special character check
    if re.search(r'[!@#$%^&*(),.?":{}|<>_\-\\/\[\];\'`~+=]', password):
        score += 1
    else:
        feedback.append(
            "Include at least one special character (e.g., !, @, #, $)."
        )

    # 6. Common weak patterns check
    common_patterns = ["password", "123456", "qwerty", "admin", "letmein"]
    if any(pattern in password.lower() for pattern in common_patterns):
        score = max(0, score - 2)
        feedback.append(
            "Avoid common words or predictable sequences (e.g., 'password',"
            " '123456')."
        )

    # Classify strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, feedback


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to evaluate: ")

    if not password:
        print("Error: Password cannot be empty.")
        return

    strength, feedback = check_password_strength(password)

    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("\nSuggestions to improve security:")
        for tip in feedback:
            print(f"- {tip}")
    else:
        print("Great job! Your password meets all security criteria.")


if __name__ == "__main__":
    main()
