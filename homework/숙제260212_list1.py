def list_partdelete(my_string : str, a : int, b : int) -> str:
    answer = ""
    if a % 2 == 0:
        for i, s in enumerate(my_string):
            if i >= a - 1 and i <= b - 1:
                pass
            else:
                answer += s
    else:
        for i, s in enumerate(my_string):
            if i >= a - 1:
                pass
            else:
                answer += s
    return answer

print(list_partdelete("abcdefgh", 2, 5))
