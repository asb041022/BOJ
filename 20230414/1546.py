num = int(input())
score = list(map(int, input().split()))
m_score = max(score)

result_list = []

for i in score:
    result_list.append(i/m_score*100)
average = sum(result_list)/num
print(average)