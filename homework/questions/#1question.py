def test_best(grade_info):
    """
    입력된 성적 목록에서 과목(subject)별 최고 점수를 받은 학생을 구한다.

    grade_info 예시:
        [
          [("alice", "math", 90), ("bob", "math", 95)],
          [("alice", "eng", 88), ("bob", "eng", 70)],
        ]

    반환:
        {"math": ("bob", 95), "eng": ("alice", 88)}
    """
    best_score: dict[str, tuple[str, int]] = {}
    for grade in grade_info:
        for name, subject, score in grade:
            prev = best_score.get(subject)
            if prev is None or score > prev[1]:
                best_score[subject] = (name, score)
    return best_score


print(
    test_best(
        [
            [("alice", "math", 90), ("bob", "math", 95)],
            [("alice", "eng", 88), ("bob", "eng", 70)],
        ]
    )
)
