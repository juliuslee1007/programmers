num_list = [1, 2, 3, 4, 5, 6]
even_list = [n * 2 for n in num_list if n % 2 == 0]
print(even_list)


words = ["apple", "ice", "grape", "kiwi", "banana", "fig", "melon"]
count_time = {word: words.count(word) for word in set(words)}
print(count_time)
