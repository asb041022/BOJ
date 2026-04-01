n = int(input())
fib_1 = 0
fib_2 = 1

if n <= 1 :
    print(n)

for i in range(2, n+1):
    fib_3 = fib_2 + fib_1
    fib_1 = fib_2
    fib_2 = fib_3
print(fib_1)