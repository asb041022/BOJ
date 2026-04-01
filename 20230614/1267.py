'''
영식 요금제 => 30초에 10원씩
민식 요금제 => 60초마다 15원씩
어느 요금제를 사용하는게 저렴한지
입력:
    테스트 케이스 : 통화의 개수 n개
    n개에 해당하는 통화 시간 출력
출력:
    Y M (요금제 이름) 출력 (공백) 요금 출력
    만약 요금이 같으면 Y M (공백) 요금 출력
'''

'''
N = int(input())
call_time = list(map(int, input().split()))
Y, M = 0, 0

for time in call_time:
    Y += ((time // 30) + 1) * 10
    M += ((time // 60) + 1) * 15

if Y > M:
    print('M', M)
elif M > Y:
    print('Y', Y)
else:
    print('Y M', Y)
'''

n = int(input())
nums = list(map(int, input().split())) #통화 시간을 리스트에 저장
sumY = 0
sumM = 0

for i in range(n): #n만큼 돌릴거야
    sumY += (nums[i] // 30 + 1) * 10
    sumM += (nums[i] // 60 + 1) * 15
    
if sumY == sumM:
    print("Y M {}".format(sumM))
elif sumY < sumM:
    print("Y {}".format(sumY))
else:
    print("M {}".format(sumM))
