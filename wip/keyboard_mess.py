def min_touch(keymap: list[str], targets: list[str]) -> list[int]:
    """
    (프로그래머스 '대충 만든 자판' 스타일)
    각 문자별 최소 입력 횟수를 만들고, targets마다 합산.
    만들 수 없는 문자가 있으면 해당 target은 -1.
    """
    min_press: dict[str, int] = {}
    for key in keymap:
        for idx, ch in enumerate(key, start=1):
            prev = min_press.get(ch)
            if prev is None or idx < prev:
                min_press[ch] = idx

    result: list[int] = []
    for target in targets:
        total = 0
        for ch in target:
            if ch not in min_press:
                total = -1
                break
            total += min_press[ch]
        result.append(total)
    return result

print(min_touch(["AA"], ["B"]))  # [-1]
