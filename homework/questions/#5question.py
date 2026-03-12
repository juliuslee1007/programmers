def studyweek_aver_over_3(time_list):
    """
    7일 단위로(비겹침) 평균이 3 이상인 주의 시작 인덱스(0-based)를 반환.
    예: [d0..d6], [d7..d13] ...
    """
    over_start_indices: list[int] = []
    week = 7
    for start in range(0, len(time_list), week):
        chunk = time_list[start : start + week]
        if len(chunk) < week:
            break
        if sum(chunk) / week >= 3:
            over_start_indices.append(start)
    return over_start_indices

print(studyweek_aver_over_3([1, 2, 3, 4, 5, 6, 7, 1, 2, 3, 2, 1, 2, 3]))
