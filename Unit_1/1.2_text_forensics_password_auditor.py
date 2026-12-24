# Name: [Your Name] | Roll No: [Your Roll No]
# Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

import string

paragraph = input("Enter a multi-word paragraph:\n")
password = input("Enter a candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

upper = sum(ch.isupper() for ch in paragraph)
lower = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n===== TEXT FORENSICS REPORT =====")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Character count:", len(paragraph))
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [w for w in words
                    if len(w.strip(string.punctuation)) > 1
                    and w.strip(string.punctuation).lower()
                    == w.strip(string.punctuation)[::-1].lower()]
print("Palindrome words:", palindrome_words or "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask email-like text and phone-like digit sequences in the paragraph.
masked = paragraph
for token in paragraph.split():
    clean = token.strip(".,!?;:")
    if "@" in clean and "." in clean:
        parts = clean.split("@", 1)
        name = parts[0]
        masked_token = (name[:1] + "*" * max(0, len(name) - 1) + "@" + parts[1])
        masked = masked.replace(token, masked_token)
    elif sum(ch.isdigit() for ch in clean) >= 7:
        digits_only = "".join(ch for ch in clean if ch.isdigit())
        masked_digits = "*" * max(0, len(digits_only) - 4) + digits_only[-4:]
        iterator = iter(masked_digits)
        masked_token = "".join(next(iterator) if ch.isdigit() else ch for ch in clean)
        masked = masked.replace(token, masked_token)

print("Masked preview:", masked)

checks = {
    "At least 10 characters": len(password) >= 10,
    "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "Contains no spaces": not any(c.isspace() for c in password)
}

print("\n===== PASSWORD AUDIT =====")
score = 0
for rule, passed in checks.items():
    print(("PASS" if passed else "FAIL") + " - " + rule)
    score += int(passed)

print("Password strength:", score, "/ 5")
