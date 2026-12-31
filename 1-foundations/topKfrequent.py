# array and hashing

# Given an integer array nums and an integer k, return the k most frequent elements within the array.
# The input may be unsorted. The answer is guaranteed to be unique.
# output in any order.
import heapq
from collections import Counter


def topKFrequent(nums: list[int], k: int) -> list[int]:
    seen = {}
    for num in nums:
        if num in seen:
            seen[num] += 1
        else:
            seen[num] = 1

    sorted_items = sorted(seen.items(), key=lambda x: x[1], reverse=True)
    return [num for num, freq in sorted_items[:k]]
    
    

def topKFrequent(nums: list[int], k: int) -> list[int]:
    counts = Counter(nums)
    return heapq.nlargest(k, counts.keys(), key=counts.get)
        