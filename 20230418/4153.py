'''
5**2 = 3**2 + 4**2
//5 = 0 or //3 = 0 or //4 = 0
여러개의 테스트 케이스 => while
마지막 => 0 0 0 = if 000 => break
맞음 => right 틀림 => wrong
'''
while True:
    nums = list(map(int, input().split()))
    if sum(nums) == 0:
        break
    nums.sort() #오름차순으로 정렬 => [0]**2+[1]**2=[2]**2
    if nums[0]**2 + nums[1]**2 == nums[2]**2:
        print("right")
    else:
        print("wrong")