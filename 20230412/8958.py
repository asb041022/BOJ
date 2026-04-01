'''
첫줄 : 테스트 케이스 개수
맞은 점수 => 연속되면 등차로 1씩 증가!
문자열 0에서 80까지
'''


n = int(input()) #테스트 케이스 개수 받는곳

for i in range(n):
    a = str(input())
    score = 0
    count = 1
    for j in a:
        if j == "O":
            score += count
            count += 1
        else:
            count = 1
    print(score)
            