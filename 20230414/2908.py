#문자열 뒤집는 방법 1. "문자열"[::-1] 2. reverse()

a, b = map(str, input().split()) #수 3개를 각각 문자열로 받음
re_a = int(a[::-1])
re_b = int(b[::-1])

if re_a > re_b:
    print(re_a)
else:
    print(re_b)
