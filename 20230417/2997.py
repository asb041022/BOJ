'''
등차수열 정수 4개중 3개 입력 받음 (3개 공백) list/map/int/input/split
오름차순 나열 set
큰거-작은거 뺀거 = 공차
비는 숫자 바로 앞 + 공차
혹은 비는 숫자 뒤에서 - 공차
'''
nums = list(map(int, input().split()))
nums.sort()#오름차순으로 받고

if nums[1]-nums[0] == nums[2]-nums[1]:
    print(nums[2]*2-nums[1])
elif nums[1]-nums[0] > nums[2]-nums[1]:
    print(nums[1]*2-nums[2])
else:
    print(nums[1]*2-nums[0])