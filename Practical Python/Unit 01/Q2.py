
# Accept paragraph
text = input("Enter a paragraph: ")

# Accept password
password = input("Enter a candidate password: ")

# Word and sentence count
words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n===== TEXT FORENSICS REPORT =====")

print("Word count:", len(words))
print("Sentence count:", sentences)
print("Character count:", len(text))

# Character breakdown
upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\nCharacter Breakdown:")
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

# Palindrome words
print("\nPalindrome Words:")

found = False

for word in words:
    clean = word.strip(".,!?;:()[]{}\"'").lower()

    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)
        found = True

if not found:
    print("No palindrome words found.")

# Reverse each word
print("\nReversed Words:")

for word in words:
    print(word[::-1], end=" ")

# Masked preview
print("\n\nMasked Preview:")

masked = ""

for ch in text:
    if ch.isdigit():
        masked += "*"
    else:
        masked += ch

print(masked)

# Password auditing
print("\n===== PASSWORD SECURITY REPORT =====")

score = 0

if len(password) >= 10:
    print("1. Length >= 10: Passed")
    score += 1
else:
    print("1. Length >= 10: Failed")

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("2. Mixed case: Passed")
    score += 1
else:
    print("2. Mixed case: Failed")

if any(ch.isdigit() for ch in password):
    print("3. Contains digit: Passed")
    score += 1
else:
    print("3. Contains digit: Failed")

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("4. Contains symbol: Passed")
    score += 1
else:
    print("4. Contains symbol: Failed")

if " " not in password:
    print("5. No spaces: Passed")
    score += 1
else:
    print("5. No spaces: Failed")

print("\nPassword Strength Score:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Moderate Password")
else:
    print("Weak Password")
