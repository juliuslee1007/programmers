from functools import reduce

#1
def add(sum1 : int, sum2 : int) -> int:
    return sum1 + sum2

result_add = reduce(add, [1, 2, 3, 4], 0)
print(result_add)

#2
def multiple(mult1 : int, mult2 : int) -> int:
    return mult1 * mult2

result_mult = reduce(multiple, [1, 2, 3, 4], 1)
print(result_mult)

#3
def str_add(str1 : str, str2 : str) -> str:
    return str1 + str2

result_str_add = reduce(str_add, ["a", "s", "d", "f"], "")
print(result_str_add)

#4
def biggest_num(num1 : int, num2 : int) -> int:
    if num1 > num2:
        return num1
    return num2

result_biggest_num = reduce(biggest_num, [1, 3, 4, 5])
print(result_biggest_num)

#5
def smallest_num(num1 : int, num2 : int) -> int:
    if num1 < num2:
        return num1
    return num2

result_smallest_num = reduce(smallest_num, [1, 3, 4, 5], )
print(result_smallest_num)

#6
def only_sum_even(sum1 : int, sum2) -> int:
    if sum1 % 2 == 0 and sum2 % 2 == 0:
        return sum1 + sum2
    elif sum1 % 2 == 0:
        return sum1
    return sum2

result_only_sum_even = reduce(only_sum_even, [1, 3, 4, 6, 7, 4, 2], 0)
print(result_only_sum_even)

#7
def abs_sum(sum1 : int, sum2 : int) -> int:
    return abs(sum1) + abs(sum2)

result_abs_sum = reduce(abs_sum, [-1, -3, -6, -4], 0)
print(result_abs_sum)
