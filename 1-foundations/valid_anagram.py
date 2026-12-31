# Array and Hashing

# Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

## Sorting
def valid_anagram(s : str, t : str) -> bool:
    if len(s) != len(t):
            return False
    return sorted(s) == sorted(t)


## hash map

def valid_anagram(s: str, t: str) -> bool:
    if len(s)!=len(t):
        return False
    
    countS, countT = {},{}
    for i in range(len(s)):
        countS[s[i]] = 1 + countS.get(s[i],0)
        countS[t[i]] = 1 + countS.get(t[i],0)
    return countS == countT

s = "racecar"
t = "carrace"

print(valid_anagram(s,t))