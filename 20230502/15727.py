l = int(input())

minute = l // 5
min2 = l % 5
if min2 > 0:
    minute += 1
print(minute)