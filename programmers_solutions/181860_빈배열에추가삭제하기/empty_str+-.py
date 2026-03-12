def solution(arr, flag):
    answer = []
    for a, f in zip(arr, flag):
        if f:
            answer.extend([a] * (a * 2))
        else:
            for _ in range(a):
                if answer:
                    answer.pop()
    return answer

print(solution([3, 2, 4, 1, 3], [True, False, True, False, False]))
