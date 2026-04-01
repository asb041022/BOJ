'''
문자열 s 입력받음
첫번째 문자 r번 반복, 두번째 문자를 r번 반복 => p 등장!
p출력
첫쨰줄 = 테스트 케이스 개수
반복횟수 r 문자열 s 공백
'''

t = int(input()) #몇개 돌릴래..?

for i in range(t):
    a, b = input().split() #문자열을 입력 받아야겠찌?
    for j in b:
        print(j*int(a), end='')
    print()