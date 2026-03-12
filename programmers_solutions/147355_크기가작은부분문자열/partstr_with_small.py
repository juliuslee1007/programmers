def part_str(t: str, p: str) -> int:
    """
    프로그래머스 147355 '크기가 작은 부분 문자열'.
    t에서 길이 len(p)인 부분 문자열을 숫자로 보고, p 이하인 개수를 센다.
    """
    p_val = int(p)
    window = len(p)
    count = 0
    for i in range(0, len(t) - window + 1):
        if int(t[i : i + window]) <= p_val:
            count += 1
    return count

print(part_str("3141592", "271"))
