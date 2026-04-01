'''
dir*.exe 로 검색
입력 : 첫줄 테스트 케이스 n 개 / 둘째줄부터는 파일 이름
'''
# n = int(input())

# for _ in range(n):
#     words = list(str(input()))

n = int(input())
a = list(input())
a_len = len(a)
for i in range(n - 1):
    b = list(input())
    for j in range(a_len):
        if a[j] != b[j]:
            a[j] = '?'
print(''.join(a))