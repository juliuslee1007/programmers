def find_word_endgame_out(n : int, words : list) -> list:
    mult = set()
    res = []
    for i, word in enumerate(words):
        if word in mult or (i > 0 and words[i - 1][-1] != word[0]):
            res = [(i % n) + 1, (i // n) + 1]
        mult.add(word)
    return res
print(find_word_endgame_out(3, ["tank", "kick", "know", "wheel", "land", "dream", "mother", "robot", "tank"]))