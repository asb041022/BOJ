'''
an = a+(n-1)d
an = a*(r**(n-1))
'''
n = int(input())
an = []
for _ in range(n):
    nums = int(input())
    an.append(nums)
    if an[1] - an[0] == an[2] - an[1]:
        d = an[1] - an[0]
        print(an[0] + n*d)
    else:
        r = an[1]//an[0]
        print(nums[0]*(r**n))

'''
li = []
for _ in range(int(input())):
    li.append(int(input()))
    
ans = li[-1]
if li[2]-li[1] == li[1]-li[0]:
    ans += (li[1]-li[0])
elif li[2]//li[1] == li[1]//li[0]:
    ans *= (li[1]//li[0])

print(ans)
'''
