t = int(input())

for _ in range(t):
    word = input()
    word_li = word.split()
    reverse_word = []
    for i in word_li:
        reverse_word.append(i[::-1])
    print(" ".join(map(str, reverse_word)))