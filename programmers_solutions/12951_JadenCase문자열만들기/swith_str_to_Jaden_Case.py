def to_Jaden_Case(s: str) -> str:
    """
    프로그래머스 12951 'JadenCase 문자열 만들기'.
    연속 공백을 포함해 원래 공백 구조를 유지하면서, 각 단어의 첫 문자를 대문자로 만든다.
    """
    s = s.lower()
    out: list[str] = []
    new_word = True
    for ch in s:
        if ch == " ":
            out.append(ch)
            new_word = True
        else:
            out.append(ch.upper() if new_word else ch)
            new_word = False
    return "".join(out)

print(to_Jaden_Case("hello   iii"))
