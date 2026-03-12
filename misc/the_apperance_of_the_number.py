def find_all_able_sum(res_num : int) -> int:
    res = 0
    for num in range(1, res_num + 1):
        if res_num % num == 0:
            if num % 2 == 0:
                res += 1
    return res
print(find_all_able_sum(15))