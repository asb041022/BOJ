min = list(map(int, input().split()))
man = list(map(int, input().split()))

i_score = sum(min)
a_score = sum(man)

if i_score >= a_score:
    print(i_score)
else:
    print(a_score)