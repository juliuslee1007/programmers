def solution(l, r):
    """
    (프로그래머스 '배열 만들기 2' 스타일)
    [l, r] 범위에서 숫자 구성 문자가 0과 5만인 수를 오름차순으로 반환.
    없으면 [-1]. l,r은 int 또는 숫자 문자열 허용.
    """
    l = int(l)
    r = int(r)

    answer: list[int] = []
    # 0/5로만 이루어진 수를 생성(BFS/큐)해서 범위에 포함되는 것만 수집
    queue = [5]
    while queue:
        x = queue.pop(0)
        if x > r:
            continue
        if x >= l:
            answer.append(x)
        queue.append(x * 10)
        queue.append(x * 10 + 5)

    if not answer:
        return [-1]
    answer.sort()
    return answer

print(solution("5", "555"))
