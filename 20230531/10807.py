k = int(input()) #입력받을 정수 개수
nums = list(map(int, input().split()))
v = int(input()) #찾으려는 수

print(nums.count(v))