# Password Strength Analyzer
# Course project - security automation
# Authors: Brandon Parker (code, testing, debugging), Tommie Newman (documentation)
#
# Checks: length, character types, common passwords, patterns, repeated text.
# Note: passwords are checked in memory only. Nothing is saved or written to a file.

# ---------- SECTION 1: DATA ----------
# Local list of popular passwords. If a password CONTAINS any of these, it is flagged.
COMMON_PASSWORDS = [
    "password", "123456", "12345678", "123456789", "qwerty", "abc123",
    "letmein", "welcome", "admin", "iloveyou", "monkey", "dragon",
    "football", "baseball", "master", "login", "princess", "sunshine",
    "trustno1", "passw0rd", "p@ssw0rd", "changeme"
]

# Keyboard rows and simple sequences that attackers try early.
PATTERNS = [
    "qwerty", "asdf", "zxcv", "1234", "4321", "abcd", "0000", "1111"
]


# ---------- SECTION 2: CHECK FUNCTIONS ----------
# Each check returns a list: [points_earned, message_for_the_user]

def check_length(password):
    """Score password length. Longer is stronger. Max 3 points."""
    length = len(password)
    if length >= 16:
        return [3, "Length: excellent (" + str(length) + " characters)"]
    elif length >= 12:
        return [2, "Length: good (" + str(length) + " characters)"]
    elif length >= 8:
        return [1, "Length: fair (" + str(length) + " characters). Aim for 12+"]
    else:
        return [0, "Length: too short (" + str(length) + " characters). Use at least 8"]


def check_character_types(password):
    """Give 1 point for each character type used: lowercase, uppercase,
    numbers, symbols. Max 4 points. Reports which types are missing."""
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    # Look at every character and mark which types appear.
    for char in password:
        if char.islower():
            has_lower = True
        elif char.isupper():
            has_upper = True
        elif char.isdigit():
            has_digit = True
        else:
            has_symbol = True  # anything else counts as a symbol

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
    """Check the password against the local common-password list.
    Uses 'contains', so 'password123' is caught too. 1 point if clean."""
    lowered = password.lower()
    for common in COMMON_PASSWORDS:
        if common in lowered:
            return [0, "Common password: contains '" + common + "' (very easy to guess)"]
    return [1, "Common password: no match found in the local list"]


def check_patterns(password):
    """Look for keyboard rows or number sequences like 'qwerty' or '1234'.
    1 point if none are found."""
    lowered = password.lower()
    for pattern in PATTERNS:
        if pattern in lowered:
            return [0, "Patterns: contains keyboard/sequence pattern '" + pattern + "'"]
    return [1, "Patterns: no obvious keyboard or number sequences"]


def check_repeats(password):
    """Detect two kinds of repetition. 1 point if neither is found.
    1) The same character 3+ times in a row (aaa, 111)
    2) The whole password is one chunk repeated (abcabc, 1212)"""
    # Part 1: count how long each run of the same character is.
    count = 1
    for i in range(1, len(password)):
        if password[i] == password[i - 1]:
            count = count + 1
            if count >= 3:
                return [0, "Repeats: same character 3+ times in a row"]
        else:
            count = 1

    # Part 2: try every chunk size that divides evenly into the length.
    # If repeating the chunk rebuilds the password, it is repeated text.
    length = len(password)
    for size in range(1, length // 2 + 1):
        if length % size == 0:
            chunk = password[:size]
            if chunk * (length // size) == password:
                return [0, "Repeats: password is the same text '" + chunk + "' repeated"]

    return [1, "Repeats: no repeated characters or text"]


# ---------- SECTION 3: SCORING ----------
def get_rating(score):
    """Turn a 0-10 score into a rating word."""
    if score >= 9:
        return "STRONG"
    elif score >= 6:
        return "MODERATE"
    elif score >= 3:
        return "WEAK"
    else:
        return "VERY WEAK"


def analyze_password(password):
    """Run every check, add up the points, and return [score, messages]."""
    results = [
        check_length(password),            # index 0
        check_character_types(password),   # index 1
        check_common_password(password),   # index 2
        check_patterns(password),          # index 3
        check_repeats(password),           # index 4
    ]

    score = 0
    messages = []
    for result in results:
        score = score + result[0]
        messages.append(result[1])

    # A common password is never better than "very weak", even if it is long.
    if results[2][0] == 0 and score > 2:
        score = 2

    # A password under 8 characters is also capped at "very weak".
    if len(password) < 8 and score > 2:
        score = 2

    return [score, messages]


# ---------- SECTION 4: MAIN PROGRAM ----------
def main():
    """Ask for passwords in a loop and print the analysis until the user quits."""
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
