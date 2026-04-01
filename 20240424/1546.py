n = int(input())
score = list(map(int, input().split()))
m_scr = max(score)

result = []

for i in range(n):
    calc = score[i]/m_scr*100
    result.append(calc)
print(sum(result)/n)
