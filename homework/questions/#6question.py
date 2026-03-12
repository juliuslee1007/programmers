def leave_anagram_str(list):
    # groups = {}
    # for word in list:
    #     key = "".join(sorted(word))
    #     if key not in groups:
    #         groups[key] = []
    #     groups[key].append(word)

    keys = {''.join(sorted(word)) for word in list}

    groups = {key: [word for word in list if ''.join(sorted(word)) == key] for key in keys}
    # result = []
    # for key in groups:
    #     group = groups[key]
    #     if len(group) >= 3:
    #         group.sort()
    #         result.append(group)

    return [sorted(group) for group in groups.values() if len(group) >= 3]

print(leave_anagram_str(["act", "cat", "eat", "tea", "ate", "tap", "pat", "apt", "eta"]))