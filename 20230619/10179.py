t = int(input())

for _ in range(t):
    price = float(input())
    result = round(price*(80/100),2)
    print("$%.2f" %result)
