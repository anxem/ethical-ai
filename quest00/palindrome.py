def is_palindrome(text):
    #converting text to lowercase to make comparision of case-sensitive
    text = text.lower()

    #Removing spaces from the string and punctuation
    cleaned_text = text.replace(" ", "")

    #Reverse the string 
    reversed_text = cleaned_text[::-1]

    #compare the original and reversed versions
    if cleaned_text == reversed_text:
        return True
    else:
        return False
    
# Test cases
example = ["racecar", "hello", "A man a plan a canal Panama"]

for word in example:
    print(word, "->", is_palindrome(word))

