def find_place_kim(seoul: list[str]) -> int:
    return seoul.index("Kim")


def solution(seoul: list[str]) -> str:
    x = find_place_kim(seoul)
    return f"김서방은 {x}에 있다"


print(solution(["Jane", "Kim"]))
