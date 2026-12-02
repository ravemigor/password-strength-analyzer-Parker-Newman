# Password Strength Analyzer
# Course project - security automation
# Checks: length, character types, common passwords, patterns, repeated text
# Note: passwords are checked in memory only. Nothing is saved or written to a file.

# ---------- SECTION 1: DATA ----------
COMMON_PASSWORDS = [
    "password", "123456", "12345678", "123456789", "qwerty", "abc123",
    "letmein", "welcome", "admin", "iloveyou", "monkey", "dragon",
    "football", "baseball", "master", "login", "princess", "sunshine",
    "trustno1", "passw0rd", "p@ssw0rd", "changeme"
]

PATTERNS = [
    "qwerty", "asdf", "zxcv", "1234", "4321", "abcd", "0000", "1111"
]


# ---------- SECTION 2: CHECK FUNCTIONS ----------
# Each check returns [points_earned, message]

def check_length(password):
    length = len(password)
    if length >= 16:
        return [4, "Length: excellent (" + str(length) + " characters)"]
    elif length >= 12:
        return [3, "Length: good (" + str(length) + " characters)"]
    elif length >= 8:
        return [2, "Length: fair (" + str(length) + " characters). Aim for 12+"]
    else:
        return [0, "Length: too short (" + str(length) + " characters). Use at least 8"]


def check_character_types(password):
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    for char in password:
        if char.islower():
            has_lower = True
        elif char.isupper():
            has_upper = True
        elif char.isdigit():
            has_digit = True
        else:
            has_symbol = True

    points = 0
    missing = []

    if has_lower:
        points = points + 1
    else:
        missing.append("lowercase letters")
    if has_upper:
        points = points + 1
    else:
        missing.append("uppercase letters")
    if has_digit:
        points = points + 1
    else:
        missing.append("numbers")
    if has_symbol:
        points = points + 1
    else:
        missing.append("symbols")

    if len(missing) == 0:
        return [points, "Character types: all 4 types used"]
    else:
        return [points, "Character types: missing " + ", ".join(missing)]


def check_common_password(password):
    lowered = password.lower()
    for common in COMMON_PASSWORDS:
        if common in lowered:
            return [0, "Common password: contains '" + common + "' (very easy to guess)"]
    return [1, "Common password: no match found in the local list"]


def check_patterns(password):
    lowered = password.lower()
    for pattern in PATTERNS:
        if pattern in lowered:
            return [0, "Patterns: contains keyboard/sequence pattern '" + pattern + "'"]
    return [1, "Patterns: no obvious keyboard or number sequences"]


def check_repeats(password):
    # Same character 3+ times in a row (example: aaa, 111)
    count = 1
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            count = count + 1
            if count >= 3:
                return [0, "Repeats: same character 3+ times in a row"]
        else:
            count = 1

    # Whole password is one chunk repeated (example: abcabc, 1212)
    length = len(password)
    for size in range(1, length // 2 + 1):
        if length % size == 0:
            chunk = password[:size]
            if chunk * (length // size) == password:
                return [0, "Repeats: password is the same text '" + chunk + "' repeated"]

    return [1, "Repeats: no repeated characters or text"]


# ---------- SECTION 3: SCORING ----------
def get_rating(score):
    if score >= 9:
        return "STRONG"
    elif score >= 6:
        return "MODERATE"
    elif score >= 3:
        return "WEAK"
    else:
        return "VERY WEAK"


def analyze_password(password):
    results = [
        check_length(password),
        check_character_types(password),
        check_common_password(password),
        check_patterns(password),
        check_repeats(password),
    ]

    score = 0
    messages = []
    for result in results:
        score = score + result[0]
        messages.append(result[1])

    # A common password is never better than very weak
    if results[2][0] == 0 and score > 2:
        score = 2

    return [score, messages]


# ---------- SECTION 4: MAIN PROGRAM ----------
def main():
    print("=== Password Strength Analyzer ===")
    print("Your password is not saved or stored anywhere.")
    print("Type 'quit' to exit.\n")

    while True:
        password = input("Enter a password to check: ")

        if password.lower() == "quit":
            print("Goodbye!")
            break

        if password == "":
            print("Please enter a password.\n")
            continue

        result = analyze_password(password)
        score = result[0]
        messages = result[1]

        print("\n--- Results ---")
        for message in messages:
            print("- " + message)
        print("\nScore: " + str(score) + "/10")
        print("Rating: " + get_rating(score) + "\n")


main()
