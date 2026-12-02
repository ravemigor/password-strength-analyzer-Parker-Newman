Password Strength Analyzer
A command-line Python tool that rates how strong a password is and explains why.
Team: Brandon Parker (code, testing, debugging) and Tommie Newman (documentation)
---
1. Project Objectives
Help users understand what makes a password strong or weak.
Automate common password checks in one simple program.
Practice core Python skills: variables, if/else, loops, and functions.
Follow safe handling: passwords are never saved, stored, or written to a file.
2. Features
Length check: rewards longer passwords.
Character type check: looks for lowercase, uppercase, numbers, and symbols.
Common password check: compares against a local list of popular passwords (also catches passwords that contain one, like `password123`).
Pattern check: flags keyboard rows and sequences such as `qwerty` and `1234`.
Repeat check: flags repeated characters (`aaa`) and repeated text (`abcabc`).
Final score: 0 to 10 with a rating and a message for each check.
3. Scoring
Check	Max Points
Length (8+ = 1, 12+ = 2, 16+ = 3)	3
Character types (1 point each)	4
Not a common password	1
No keyboard/sequence patterns	1
No repeated characters or text	1
Total	10
Caps: a common password or a password under 8 characters can score no higher than 2.
Score	Rating
9-10	STRONG
6-8	MODERATE
3-5	WEAK
0-2	VERY WEAK
4. Prerequisites
Python 3 (any recent version)
A terminal or an editor such as VS Code
No extra libraries. The program uses only built-in Python.
5. Setup
Clone or download this repository:
```
   git clone <your-repo-url>
   ```
Open the project folder in a terminal or VS Code.
6. How to Run
In the project folder, run:
```
   python analyzer.py
   ```
(On some systems use `python3 analyzer.py`.)
Type a password when prompted and press Enter.
Read the results. Type `quit` to exit.
Note: the password is visible as you type. Do not test your real passwords. Use sample passwords instead.
7. Example Output
```
Enter a password to check: Password123

--- Results ---
- Length: good (11 characters)
- Character types: missing symbols
- Common password: contains 'password' (very easy to guess)
- Patterns: no obvious keyboard or number sequences
- Repeats: no repeated characters or text

Score: 2/10
Rating: VERY WEAK
```
8. Test Cases
Input	Expected Rating
`abc`	VERY WEAK (too short)
`Password123`	VERY WEAK (common)
`abcabcabc`	WEAK (repeated text)
`Tr0ub4dor\&3x!Lamp`	STRONG
9. Project Structure
```
analyzer.py   - the full program (data, checks, scoring, main loop)
README.md     - project documentation
```
Code layout in `analyzer.py`:
Section 1 - Data: `COMMON\_PASSWORDS` and `PATTERNS` lists
Section 2 - Check functions: `check\_length`, `check\_character\_types`, `check\_common\_password`, `check\_patterns`, `check\_repeats`
Section 3 - Scoring: `analyze\_password`, `get\_rating`
Section 4 - Main program: `main` (input loop)
10. Limitations
The common-password list is small. Real attackers use lists with millions of entries.
The pattern list covers only simple sequences.
Substitutions like `p@ssw0rd` are only caught if they appear in the list.
This is a learning tool. It does not guarantee a password is safe.
11. Security Notes
Passwords exist only in memory while the program runs.
Nothing is logged, saved, or sent over a network.
Best practice: use a long passphrase and a password manager, and turn on multi-factor authentication.
