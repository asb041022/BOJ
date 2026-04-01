'''
여러개의 테스트 케이스 => while문
00이 나오면 break
평균과 중앙값을 같게 하는 가장 작은 정수 c 작성
=> (a + b + c)/3 = sorted(a,b,c)를 했을때 2번째 출력
a, b를 입력 받고 c 최소를 출력하는 문제
a < b => c 최소를 구해야함 = c < a
'''
while True:
    a, b = map(int, input().split())
    if a == b == 0:
        break
    else:
        print(2*a-b)