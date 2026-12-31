# Sliding Window Technique
# need to redo as the second idea is not that well understood

# Given daily stock prices, find the maximum profit from one purchase and a sale on a later day.

# BruteForce 
def stock_path(path: list[int]) -> list[int]:
    Profit = 0
    entry,exit =0,1
    for i in range(len(path)):
        for j in range(i+1,len(path)):
            current = path[j] - path[i]
            if current > Profit:
                Profit = current
                entry,exit = i,j
    return [entry, exit, Profit]

AAPL = [10, 11, 9,15,17,19,8,20,25]

print(stock_path(AAPL)) ## this O(N^2) in the worst case.


def best_time(path: list[int]) -> list[int]:
    best_profit = 0
    entry,exit =0,0
    min_i = 0

    for j in range(1, len(path)):
        if path[j]<path[min_i]:
            min_i = j
        elif path[j]-path[min_i] > best_profit:
            best_profit = path[j]-path[min_i]
            entry,exit = min_i, j
    return [entry, exit, best_profit]

print(best_time(AAPL)) ##this O(N)

# it's kind of like two pointer, where one moves slowly the other moves fast, both forward.
# you track the candidate buying day, and only update it when the there is day after it such that the profit is better than the current max_profit