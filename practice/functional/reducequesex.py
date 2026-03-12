from functools import reduce

nums = [1, 2, 3, 4]

def add(first, second):
    return first + second

result = reduce(add, nums, 0)
print(result)