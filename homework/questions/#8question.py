def leave_len_twoormore(s: str) -> dict[str, int]:
    """
    길이 2 이상 부분문자열의 빈도를 세어 dict로 반환(연습용).
    """
    counts: dict[str, int] = {}
    for i in range(len(s)):
        for j in range(i + 2, len(s) + 1):
            sub = s[i:j]
            counts[sub] = counts.get(sub, 0) + 1
    return counts

print(leave_len_twoormore("banana").get("an"))
