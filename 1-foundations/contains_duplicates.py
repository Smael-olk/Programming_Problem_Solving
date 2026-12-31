# Array and Hashing

##  Given an integer array "nums", return true if any value appears more than once in the array, otherwise return false.
import random

### brute force solution : 
# element by element comparison

def has_duplicate(nums: list) -> bool :
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i] == nums[j]:
                return True
    return False

example = [random.randint(0,20) for i in range(5)]



### hash set solution 1 :
# hash set : if not seen hash, otherwise return True

def has_duplicate(nums :list)-> bool:
    seen = set()
    for i in nums:
        if i in seen:
            return True
        seen.add(i)
    return False

print(example)
print(has_duplicate(example))


## hash set solution 2
def has_duplicate(nums : list)-> bool:
    return  len(set(nums)) < len(nums)

print(example)
print(has_duplicate(example))