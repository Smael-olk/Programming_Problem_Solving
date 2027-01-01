# Two Pointer

# Given a string s, return true if it is a palindrome, otherwise return false.
# A palindrome is a string that reads the same forward and backward. It is also case-insensitive and ignores all non-alphanumeric characters.
# Note: Alphanumeric characters consist of letters (A-Z, a-z) and numbers (0-9).

# brute force :
def isPalindrome(s: str) -> bool:
        newStr = ''
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]

# using filter
def isPalindrome(s: str) -> bool:
    s1 = ''.join(filter(str.isalnum, s)).lower()
    return s1 == s1[::-1]  

s = "Was it a car or a cat I saw?"
print(isPalindrome(s))



#### TWO POINTER 
def isPalindrome( s: str) -> bool:
    l, r = 0, len(s) - 1

    while l < r:
        while l < r and not alphaNum(s[l]):
            l += 1
        while r > l and not alphaNum(s[r]):
            r -= 1
        if s[l].lower() != s[r].lower():
            return False
        l, r = l + 1, r - 1
    return True

def alphaNum(c):
    return (ord('A') <= ord(c) <= ord('Z') or
            ord('a') <= ord(c) <= ord('z') or
            ord('0') <= ord(c) <= ord('9'))

s = "Was it a car or a cat I saw?"
print(isPalindrome(s))