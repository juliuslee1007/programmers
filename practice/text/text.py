text = "apple banana apple kiwi banana apple grape"
t_list = []
current = ""

for char in text:
    if char == " ":
        if current:
            t_list.append(current)
            current = ""
    else:
        current += char
if current != "":
    t_list.append(current)

print(t_list)

unique = set(t_list)
counts = {word: t_list.count(word) for word in unique}

print(counts)

result = [word for word in t_list if len(word) >= 5]
print(result)