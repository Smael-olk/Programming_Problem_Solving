# Given an array of integers nums and an integer target, return the indices i and j such that nums[i] + nums[j] == target and i != j.

def twoSum(nums : list[int], target : int)-> list[int]:
    nums.sort()
    left,right = 0, len(nums)-1
    while left < right:
        current = nums[left] + nums[right]
        if current == target:
            return [left,right]
        elif current < target:
            left+=1
        elif current > target :
            right-=1
        else:
            return -1

nums = [3,4,5,6]
target = 9

print(twoSum(nums, target))