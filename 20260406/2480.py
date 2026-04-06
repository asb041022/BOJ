dice = list(map(int, input().split()))
dice.sort() 

if dice[0]==dice[1]==dice[2]: #3눈 모두 같을때
    print(10000+int(dice[0])*1000)
elif dice[0]==dice[1] or dice[1]==dice[2]: #2눈 같을때
    print(1000+int(dice[1])*100)
else:
    print(int(dice[2])*100)