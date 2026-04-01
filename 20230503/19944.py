'''
뉴비 = 1학년 혹은 2학년
올드비 = n학년 이하이면서 뉴비가 아닌 학생
TLE = 뉴비도 아니면서 올듭지도 아닌 학생

입력값 : n(올드비 기준) 공백 m(현재 학년)
출력값 : m학년이 뉴비 > NEWBIE! / 올드비 > OLDBIE! / TLE > TLE!
'''
n, m = map(int, input().split())

if m == 1 or m == 2:
    print("NEWBIE!")
elif 2 < m <= n:
    print("OLDBIE!")
else:
    print("TLE!")