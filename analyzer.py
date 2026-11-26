# analyzer.py - Password Strength Analyzer
# Authors: Brandon Parker, Tommie Newman

def check_length(password):
    length = len(password)
    if length >= 12:
        return "Good length"
    else:
        return "Too short - use at least 12 characters"

password = input("Enter a password to analyze: ")
print(check_length(password))