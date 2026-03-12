def secret_code_us(s: str, skip: str, index: int) -> str:
    """
    프로그래머스 155652 '둘만의 암호'.
    skip에 포함된 문자를 제외한 알파벳에서 index만큼 앞으로 이동.
    """
    skip_set = set(skip)
    alpha = [chr(ord("a") + i) for i in range(26) if chr(ord("a") + i) not in skip_set]
    pos = {ch: i for i, ch in enumerate(alpha)}
    n = len(alpha)

    out: list[str] = []
    for ch in s:
        out.append(alpha[(pos[ch] + index) % n])
    return "".join(out)

print(secret_code_us("aukks", "wbqd", 5))
