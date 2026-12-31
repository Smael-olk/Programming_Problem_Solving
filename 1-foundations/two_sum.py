# Array and Hashing


# Given an array of integers nums and an integer target, return the indices i and j such that nums[i] + nums[j] == target and i != j.

### Brute Force
def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []

### Sorting + Two pointer
def twoSum(nums, target):
    pairs = sorted(enumerate(nums), key=lambda x: x[1])
    left, right = 0, len(nums) - 1
    while left < right:
        current = pairs[left][1] + pairs[right][1]
        if current == target:
            return [pairs[left][0], pairs[right][0]]
        elif current < target:
            left += 1
        else:
            right -= 1
    return -1

nums = [3,4,17,8,5,6]
target = 9

print(twoSum(nums, target))