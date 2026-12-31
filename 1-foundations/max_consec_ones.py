# Array and Hashing

def find_consec_ones(nums: list[int]) -> int:
    max_run = 0
    counter = 0
    for i in nums:
        if i == 0:
            max_run = max(max_run, counter)
            counter = 0
        else:
            counter += 1
    return max(max_run, counter) 

nums = [1,1,0,1,1,1]
print(find_consec_ones(nums))

nums = [1,0,1,1,0,1]
print(find_consec_ones(nums))