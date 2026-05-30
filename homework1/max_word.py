import re

with open('example.txt', 'r', encoding='utf-8') as file:
    text = file.read()

words = re.findall(r'\b[\wа-яА-ЯёЁ]+\b', text)

max_len = 0
max_words = []

for word in words:
    if len(word) > max_len:
        max_len = len(word)
        max_words = [word]
    elif len(word) == max_len:
        if word not in max_words:
            max_words.append(word)

for word in max_words:
    print(word)