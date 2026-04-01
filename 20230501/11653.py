num = int(input())

if num == 1:
    print('')
for i in range(2, num+1): #2부터 num까지 하나씩 대입하면서 나눠줄건데
    while i <= num:
        if num % i == 0:
            print(i)
            num //= i
        else:
            i += 1