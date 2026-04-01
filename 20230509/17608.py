import sys

n = int(sys.stdin.readline())
nums = [int(sys.stdin.readline()) for _ in range(n)]






'''
n = int(input()) #몇개가 들어갈지 입력 받음
nums = [] #n개의 숫자가 들어갈 리스트
cnt = 1

for _ in range(n): #n만큼 입력을 받을거고
    h = int(input())
    nums.append(h) #그걸 nums 리스트에 넣어줄거야

in_max = nums.index(max(nums)) #nums 중에서 가장 큰 수의 인덱스 번호
new_nums = nums[in_max:] #Max~끝까지를 새로운 리스트에 저장
new_nums.reverse() #뒤에서부터 보기 불편하니 뒤집어주고

for i in range(0, len(new_nums)): #0번째~인덱스 끝까지 돌릴건데
    if new_nums[i] < new_nums[i+1]: #만약 전자가 후자보다 작으면
        cnt += 1 #기둥이 보일테니 +1 해주고
print(cnt)
'''

'''
import sys
input = sys.stdin.readline

N = int(input())

all = list()

for _ in range(N):
    data = int(input())
    all.append(data)

count = 0
start = 0

for i in range(1, N+1):
    target = all[-i]
    if target > start:
        count += 1
        start = target

print(count)
'''