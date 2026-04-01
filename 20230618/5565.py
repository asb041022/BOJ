all = int(input())

book_sum = 0

for _ in range(1, 9+1, 1):
    book = int(input())
    book_sum += book
print(all - book_sum)