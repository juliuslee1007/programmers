def solution(code: str) -> str:
    """
    프로그래머스 181932 '코드 처리하기'.
    mode = 0에서 시작.
    - code[i] == '1'이면 mode 토글
    - mode == 0: 짝수 인덱스 문자 추가
    - mode == 1: 홀수 인덱스 문자 추가
    결과가 비면 'EMPTY'
    """
    mode = 0
    out: list[str] = []
    for i, ch in enumerate(code):
        if ch == "1":
            mode = 1 - mode
            continue
        if (mode == 0 and i % 2 == 0) or (mode == 1 and i % 2 == 1):
            out.append(ch)
    return "".join(out) if out else "EMPTY"

print(solution("abc1abc1abc"))
