# Exercise 02 – Strengthening Through Variations

## Problem Description
I extended my palindrome function so that it can dothe following.....
- Ignores spaces and punctuation (only letters and digits matter)
- Treating uppercase and lowercase letter as the same 
- it should Returns the original string positions where the palindrome check fail



## Updated Python Code
import string

def is_palindrome_extended(text):
    # Step 1: Convert text to lowercase for case‑insensitive comparison
    text = text.lower()

    # Step 2: Remove spaces separately
    no_space_text = ""
    space_positions = []  # tracks original positions
    for index, char in enumerate(text):
        if char != " ":  # ignore spaces only
            no_space_text += char
            space_positions.append(index)

    # Step 3: Remove punctuation separately
    cleaned_text = ""
    cleaned_positions = []
    for i, char in enumerate(no_space_text):
        if char not in string.punctuation:  # ignore punctuation
            cleaned_text += char
            cleaned_positions.append(space_positions[i])

    # Step 4: Two-pointer check for mismatch
    left = 0
    right = len(cleaned_text) - 1

    while left < right:
        if cleaned_text[left] != cleaned_text[right]:
            return False, (cleaned_positions[left], cleaned_positions[right])
        left += 1
        right -= 1

    return True, None


# -------- Testing the function --------
examples = [
    "racecar",
    "hello",
    "A man, a plan, a canal: Panama",
    "No lemon, no melon!",
    "abcYcba",
]

for word in examples:
    result, position = is_palindrome_extended(word)
    if result:
        print(f"'{word}' -> Palindrome")
    else:
        print(f"'{word}' -> Not Palindrome. Mismatch at original index {position}")


## Reflect on what AI added that you didn't consider initially.

After finishing my version, i asked AI(COPILOT) what can be improved on and the following is what i undrestood from the feedback

1. Using isalnum() make the function shorter
2. AI also pointed out that thae two pointer method is more effient than the reversing the whole string everytime 
3. Returning original indices is the best approach because it gives more useful information to whoever is using the function.

