def dice_score(a: int, b: int, c: int, d: int) -> int:
    """
    프로그래머스 181916 '주사위 게임 3' 규칙 구현.
    """
    nums = [a, b, c, d]
    counts: dict[int, int] = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1

    items = sorted(counts.items(), key=lambda kv: (-kv[1], -kv[0]))

    # 4개 동일
    if len(items) == 1:
        p = items[0][0]
        return 1111 * p

    # 3개 동일 + 1개
    if len(items) == 2 and items[0][1] == 3:
        p = items[0][0]
        q = items[1][0]
        return (10 * p + q) ** 2

    # 2개+2개
    if len(items) == 2 and items[0][1] == 2 and items[1][1] == 2:
        p = items[0][0]
        q = items[1][0]
        return (p + q) * abs(p - q)

    # 2개 동일 + 나머지 2개는 모두 다름
    if len(items) == 3 and items[0][1] == 2:
        others = sorted([x for x, c in counts.items() if c == 1])
        return others[0] * others[1]

    # 전부 다름
    return min(nums)

print(dice_score(2, 4, 2, 2))
