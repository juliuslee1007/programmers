def remain_one(n : int) -> int:
    answ = 0
    for i in range(1, n):
        if n % i == 1 and answ == 0:
            answ += i
    return answ
# def solution(n):
#    return [x for x in range(2, n + 1) if n % x == 1][0] 

print(remain_one(10))