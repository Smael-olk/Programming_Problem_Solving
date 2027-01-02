# Two pointers

# Given an array of integers numbers that is sorted in non-decreasing order.
# Return the indices (1-indexed) of two numbers, [index1, index2], such that they add up to a given target number target and index1 < index2.


# Using hash map

def two_sum_2(nums : list[int], target : int) -> list[int]:
    seen = {}
    for i in range(len(nums)):  
        need = target - nums[i]
        if need in seen :
            return [seen[need]+1 , i+1] 
        seen[nums[i]] = i
    return []

# Using two pointer
def two_sum(nums : list[int], target : int) -> list[int]:
    l,r = 0, len(nums)-1
    while l<r:
        cur = nums[l] + nums[r]
        if cur > target:
            r-=1
        elif cur < target:
            l+=1
        else:
            return [l+1,r+1]
    return []



        
    
    
