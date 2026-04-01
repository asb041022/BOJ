'''
입력은 6행으로 되어있으며, 각 행에 1개의 정수가 주어진다.
1행에는 JOI의 물리 시험의 점수 A가 주어진다.
2행에는 JOI의 화학 시험의 점수 B가 주어진다.
3행에는 JOI의 생물 시험의 점수 C가 주어진다.
4행에는 JOI의 지구과학의 시험 점수 D가 주어진다.
5행에는 JOI의 역사 시험의 점수 E가 주어진다.
6행에는 JOI의 지리 시험의 점수 F가 주어진다.
입력한 정수 A, B, C, D, E, F는 모두 0이상 100이하이다.
'''
'''
#리스트로 4개, 2개를 받고 오름차순으로 정리 후 3개, 1개씩 새로운 리스트에 추가
#리스트값을 다 더하면 되지 않을까ㅇㅁㅇ!!!

#4개 과목부터 해보자
sub = [] #빈 리스트에 하나씩 추가해줄거야
sum = 0

for _ in range(4): #총 4번 입력 받을거고
    sub.append(int(input())) #위에 빈 리스트에 하나씩 추가해줄거야

s_list = sorted(sub, reverse=True) #그걸 내림차순으로 정리할거고

for i in range(3): #정리한거중 앞에서부터 3개만 더할거야
    sum += s_list[i]
print(sum) #그걸 프린트해..?
'''

sub1 = [] #빈 리스트에 하나씩 추가해줄거야
sub2 = []
sum = 0

for _ in range(4): #총 4번 입력 받을거고
    sub1.append(int(input())) #위에 빈 리스트에 하나씩 추가해줄거야
for _ in range(2):
    sub2.append(int(input()))
    
s1_list = sorted(sub1, reverse=True) #그걸 내림차순으로 정리할거고
s2_list = sorted(sub2, reverse=True)

for i in range(3): #정리한거중 앞에서부터 3개만 더할거야
    sum += s1_list[i]
for j in range(1):
    sum += s2_list[j]

print(sum) #그걸 프린트해..?



