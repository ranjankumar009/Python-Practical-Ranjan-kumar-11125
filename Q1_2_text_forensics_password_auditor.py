# Name: Ranjan Kumar
# Roll Number: 111125
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor

SPECIALS = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"


def mask_token(word):
    """Mask emails and long phone numbers using slicing."""
    core = word.strip(",.;:!?")
    if "@" in core and "." in core.split("@")[-1]:
        local, domain = core.split("@", 1)
        return local[0] + "*" * (len(local) - 1) + "@" + domain
    if core.isdigit() and len(core) >= 10:
        return core[:2] + "*" * (len(core) - 4) + core[-2:]
    return word


def text_report(text):
    words = text.split()
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    upper = sum(1 for c in text if c.isupper())
    lower = sum(1 for c in text if c.islower())
    digits = sum(1 for c in text if c.isdigit())
    spaces = sum(1 for c in text if c.isspace())
    special = len(text) - upper - lower - digits - spaces

    cleaned = [w.strip(",.;:!?\"'()").lower() for w in words]
    palindromes = sorted({w for w in cleaned if len(w) > 1 and w == w[::-1]})
    reversed_words = [w[::-1] for w in words]
    masked = " ".join(mask_token(w) for w in words)

    print("\n------ TEXT FORENSICS REPORT ------")
    print(f"Word count        : {len(words)}")
    print(f"Sentence count    : {len(sentences)}")
    print("Character breakdown:")
    print(f"  Uppercase       : {upper}")
    print(f"  Lowercase       : {lower}")
    print(f"  Digits          : {digits}")
    print(f"  Special symbols : {special}")
    print(f"  Spaces          : {spaces}")
    print(f"Palindrome words  : {palindromes if palindromes else 'None'}")
    print(f"Reversed words    : {' '.join(reversed_words)}")
    print(f"Masked preview    : {masked}")


def password_report(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Contains uppercase and lowercase", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Contains a digit", any(c.isdigit() for c in pwd)),
        ("Contains a symbol", any(c in SPECIALS for c in pwd)),
        ("Contains no spaces", " " not in pwd),
    ]
    score = 0
    print("\n------ PASSWORD POLICY AUDIT ------")
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        score += 1 if ok else 0
    label = {5: "Very Strong", 4: "Strong", 3: "Moderate"}.get(score, "Weak")
    print(f"Strength score: {score}/5 ({label})")


def main():
    text = input("Enter a paragraph: ")
    pwd = input("Enter a candidate password: ")
    text_report(text)
    password_report(pwd)


if __name__ == "__main__":
    main()
