'''
5명의 점수를 입력 받아야함
if 점수 < 40 무조건 40점으로
if 점수 >= 40 본인 점수대로
(점수 합산) // 5 = 평균점수
'''
# score = int(input())
#여기에 쓰면 input을 한번밖에 안받음

s_list = []

for i in range(5):
    score = int(input()) #여기에 써야 input을 총 5번 받을 수 있음
    if score < 40:
        s_list.append(40)
    else:
        s_list.append(score)

print(sum(s_list)//5)
