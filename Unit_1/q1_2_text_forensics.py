# Name: Ayush Wankhade
# Roll Number: RU-25-10359
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re


def mask_word(word):
    """Mask emails and phone numbers."""
    core = word.strip(".,;:!?()")
    if "@" in core:
        at = core.index("@")
        return core[0] + "*" * (at - 1) + core[at:]
    digits = core.replace("-", "").replace("+", "")
    if digits.isdigit() and len(digits) >= 10:
        return "*" * (len(digits) - 4) + digits[-4:]
    return word


def analyse_text(text):
    words = [w.strip(".,;:!?\"'()") for w in text.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    upper = sum(c.isupper() for c in text)
    lower = sum(c.islower() for c in text)
    digits = sum(c.isdigit() for c in text)
    spaces = sum(c.isspace() for c in text)
    special = len(text) - upper - lower - digits - spaces
    palins = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})

    print("\n----- TEXT REPORT -----")
    print(f"Words      : {len(words)}")
    print(f"Sentences  : {len(sentences)}")
    print(f"Uppercase  : {upper}\nLowercase  : {lower}\nDigits     : {digits}")
    print(f"Special    : {special}\nSpaces     : {spaces}")
    print(f"Palindrome words: {palins if palins else 'None'}")
    print(f"Reversed words  : {' '.join(w[::-1] for w in words)}")
    print(f"Masked preview  : {' '.join(mask_word(w) for w in text.split())}")


def audit_password(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Mixed case (upper & lower)": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Contains a digit": any(c.isdigit() for c in pwd),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in pwd),
        "No spaces": " " not in pwd,
    }
    score = sum(rules.values())
    print("\n----- PASSWORD AUDIT -----")
    for rule, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {rule}")
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    para = input("Enter a paragraph: ")
    pwd = input("Enter a candidate password: ")
    analyse_text(para)
    audit_password(pwd)
