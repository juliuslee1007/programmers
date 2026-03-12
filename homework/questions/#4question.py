from collections import Counter


def once_word(sentences):
    sentence = ''.join(sentences)
    char_count = Counter(sentence)
    return ''.join(char for char in sentence if char_count[char] == 1)