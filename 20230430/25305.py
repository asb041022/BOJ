'''
응시자수 n명
상받는 사람 수 k
각 학생의 점수 x가 공백으로
'''
# n, k = map(int, input().split())
# s_list = []

# for _ in range(n):
#     score = list(map(int, input().split()))
#     s_list = sorted(score)
#     reversed_list = list(reversed(s_list))
#     print(' '.join((map(str, reversed_list[0:k]))))

n,k = map(int,input().split())
scores = list(map(int,input().split()))

scores.sort(reverse=True)

print(scores[k-1])