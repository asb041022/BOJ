apple1, orange1 = map(int, input().split())
apple2, orange2 = map(int, input().split())
plan1 = apple1 + orange2
plan2 = apple2 + orange1

print(min(plan1,plan2))