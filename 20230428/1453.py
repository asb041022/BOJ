'''
자리에 사람이 없으면 가능
있으면 거절
거절당한 사람 수 출력
'''

n = int(input())  #손님 수
customer = list(map(int, input().split())) #손님이 앉고싶은 자리
no_cus = 0 #거절당한 손님 수
chair = [] #피씨방 자리 번호들 추가할 곳

for i in range(n): #손님 수만큼 for문을 돌릴건데
    if customer[i] not in chair: #만약 손님이 원하는 자리가 자리 번호 리스트에 없으면
        chair.append(customer[i]) #자리 번호 리스트에 손님이 원했던 번호를 추가하고
    else: #만약 손님이 이미 리스트에 존재하는 자리를 원한다면
        no_cus += 1 #거절당한 리스트에 추가하고
print(no_cus)