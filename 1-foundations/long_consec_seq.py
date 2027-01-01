# arrays and hashing

# Given an array of integers nums, return the length of the longest consecutive sequence of elements that can be formed.
#A consecutive sequence is a sequence of elements in which each element is exactly 1 greater than the previous element. The elements do not have to be consecutive in the original array.

# Brute Force O(n^2)

def find_len_longest_seq(nums : list[int]) -> int:
    res = 0
    store = set(nums)

    for num in nums :
        streak, curr = 0, num
        while curr in store:
            streak +=1
            curr +=1
        res = max(res, streak)
    return res


nums = [0,3,2,5,4,6,1,1]
print(find_len_longest_seq(nums))