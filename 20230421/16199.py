'''
만나이 = 처음:0 / 생일 당일부터 1살씩
세는 나이 = 처음:1 / 년도가 바뀔때부터 1살씩
연 나이 = 처음:0 / 태어난 년도가 지나야 1살씩

만약 생일이 2003년 3월 5일
만나이 = 내년 3월 5일부터 1살
세는 나이 = 처음엔 1살, 연도가 바뀔때부터 2살
연 나이 = 처음엔 0살, 연도가 바뀔때부터 1살
'''

#만나이부터 해보자
y, m, d = map(int, input().split())
ny, nm, nd = map(int, input().split())
age = 0

for _ in range(ny-y):
    if nm >= m and nd >= d:
        age += 1
    elif ny == y:
        age == age
print(age)

#세는나이
for _ in range(ny-y):
    if ny > y:
        age += 1
    else:
        age == 1
    
print(age)

#연나이
for _ in range(ny-y):
    if ny == y:
        age == age
    elif ny > y:
        age = ny-y
print(age)


'''
y1, m1, d1 = map(int, input().split())
y2, m2, d2 = map(int, input().split())
man_old = 0
if m1 < m2:
    man_old = y2-y1
elif m1 == m2:
    if d1 <= d2:
        man_old = y2-y1
    else:
        man_old = y2-y1-1
else:
    man_old = y2-y1-1
count_old = y2-y1+1
year_old = y2-y1
print(man_old)
print(count_old)
print(year_old)
'''

