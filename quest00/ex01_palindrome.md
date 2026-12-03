# Step 1 - Do it yourself
### Write pseudocode for a function that checks if a string is a palindrome.
## Step 1: Pseudocode

 Take the input string
 Convert all characters to lowercase
 Remove spaces from the string
 Reverse the cleaned string
 Compare the original cleaned string with the reversed one
 If they are the same, it is a palindrome

### Implement your solution in Python.
def is_palindrome(text):
    #converting text to lowercase to make comparision of case-sensitive
    text = text.lower()

    #Removing spaces from the string 
    cleaned_text = text.replace(" ", "")

    #Reverse the string 
    reversed_text = cleaned_text[::-1]

    #compare the original and reversed versions
    if cleaned_text == reversed_text:
        return True
    else:
        return False
    
# Test cases
words = ["racecar", "hello", "A man a plan a canal Panama"]

for word in words:
    print(word, "->", is_palindrome(word))



### Test with examples like "racecar", "hello", and "A man a plan a canal Panama".
racecar -> True
hello -> False
A man a plan a canal Panama -> True

#### Add comments explaining your reasoning.

for the strings in the example returns a boolean function(true/false)because the it follows the rule of a palindrome.

##### STEP 2

### Time Complexity:
The function run in O(n) times because it processes the string multiple times for lowercasing, spaceremoval, reversing, and comparing.

### Edge Cases:
The function does not handle punctuation or non-space whitespace characters. Sentences with commas or symbols would fail. Empty strings and single-character strings are handled correctly.

### Better Approaches:
A two-pointer approach could avoid creating a reversed string and reduce space complexity to O(1). Input cleaning could also be improved by removing all non-alphanumeric characters.


#### Step 3 - Reflection

### What did you learn from solving it before asking AI?
I learnt that the deep thinking ptofits than just asking ai and understanding the question by translating the question to my local languge give insight to the solution

### How is your understanding different now?
Using AI makes it looks better and Advanced 

### Could you now write similar functions (e.g., reverse a string) without help?
 Yes

 