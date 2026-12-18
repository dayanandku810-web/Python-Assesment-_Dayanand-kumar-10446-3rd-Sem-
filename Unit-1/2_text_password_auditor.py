#  | Unit: 1 | Question: 1.2

import re


def mask_contact(token: str) -> str:
    if "@" in token and "." in token.split("@")[-1]:
        user, domain = token.split("@", 1)
        masked_user = user[0] + "*" * max(1, len(user) - 1) if user else "*"
        return f"{masked_user}@{domain}"
    digits = "".join(ch for ch in token if ch.isdigit())
    if len(digits) >= 7:
        return "*" * (len(digits) - 4) + digits[-4:]
    return token


def audit_text(paragraph: str) -> dict:
    words = paragraph.split()
    sentences = [s.strip() for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    symbols = len(paragraph) - (upper + lower + digits + spaces)

    cleaned_words = [w.strip(".,!?;:\"'()[]{}") for w in words]
    palindromes = [w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in cleaned_words if w]

    masked_tokens = [
        mask_contact(w) if ("@" in w or sum(c.isdigit() for c in w) >= 7) else w
        for w in words
    ]

    return {
        "words": len(words),
        "sentences": len(sentences),
        "upper": upper,
        "lower": lower,
        "digits": digits,
        "symbols": symbols,
        "spaces": spaces,
        "palindromes": palindromes,
        "reversed_words": reversed_words,
        "masked_preview": " ".join(masked_tokens),
    }


def audit_password(password: str) -> tuple[int, list[str]]:
    checks = {
        "Length >= 10": len(password) >= 10,
        "Mixed case": any(c.islower() for c in password) and any(c.isupper() for c in password),
        "Contains digit": any(c.isdigit() for c in password),
        "Contains symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No spaces": " " not in password and not any(c.isspace() for c in password),
    }
    score = sum(1 for passed in checks.values() if passed)
    failed = [name for name, passed in checks.items() if not passed]
    return score, failed


def main() -> None:
    paragraph = input("Enter a paragraph:\n").strip()
    password = input("Enter a candidate password: ")

    text_report = audit_text(paragraph)
    print("\n--- Text Forensics Report ---")
    for k, v in text_report.items():
        print(f"{k}: {v}")

    score, failed = audit_password(password)
    print("\n--- Password Policy Audit ---")
    print(f"Score: {score}/5")
    if failed:
        print("Failed rules:", ", ".join(failed))
    else:
        print("All 5 security rules passed.")


if __name__ == "__main__":
    main()