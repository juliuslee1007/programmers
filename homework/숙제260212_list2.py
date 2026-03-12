def listslice_select(num_list: list, info: list, n: int) -> list:
    """
    연습용 슬라이싱 함수.
    - info = [a, b, c] (1-based index a,b / step c)
    - n == 1: a..b 범위 선택 후 step 적용
    - n != 1: 1..b 범위 선택 후 step 적용
    """
    a, b, c = info
    if n == 1:
        selected = num_list[a - 1 : b]
    else:
        selected = num_list[:b]
    return selected[::c]

print(listslice_select(list("abcdefgh"), [2, 5, 2], 1))
