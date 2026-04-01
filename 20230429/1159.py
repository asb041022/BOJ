'''
성의 첫 글자가 같은 선수 5명 선발
5명보다 적으면 기권
첫줄 => n 명 입력 받고
n명만큼의 선수 성 주어짐

5명 출력 불가 => PREDAJA
선발 가능 => 성의 첫 글자를 사전 순으로 공백 없이 모두 출력

n만큼 입력을 받고
리스트 첫글자를 다른 리스트에 다 받은 후에
같은게 5개 이상이면 새로운 리스트에 추가해준 후
sorted로 정렬하고 프린트
만약 리스트에 값이 없으면 PREDAJA 출력
'''
from collections import Counter

first_name = []
result = []

n = int(input())
for i in range(n):
    name = input()
    first_name.append(name[0])

name_count = Counter(first_name)

if len(name_count) >= 5:
    print(''.join(sorted(name_count)))
else:
    print("PREDAJA")

'''
n = int(input())

# 딕셔너리 생성
count = {}

for _ in range(n):
    name = input()
    first = name[0]
    
    # 딕셔너리에 있으면 key값 +1, 없으면 1로 설정
    if first in count:
        count[first] += 1
    else:
        count[first] = 1

team = []

# print(count) 


# for루프에서는 dic자료형을 반복할수없음
# .items 메서드를 사용하여 dic자료형을 반복하도록 만듦
# letter, cnt 변수에 for 루프로 값 할당
for letter, cnt in count.items():
    if cnt >= 5:
        team.append(letter)

if team:
    team.sort()
    print(''.join(team))
else:
    print("PREDAJA")
'''