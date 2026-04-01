c = int(input()) #테스트 케이스

for _ in range(c):
    n = input().split() #전체 다 입력 받을건데 그중
    students = int(n[0]) #처음 받는건 학생 수
    scores = list(map(int, n[1:])) #그후 나머지는 성적
    s_sum = sum(scores) #성적의 총 합을 구하고
    average = s_sum / students #평균을 구해
    
    cnt = 0 #평균을 넘는 애들이 몇명인지 카운드 할거야
    
    for i in range(students): #학생수만큼 돌릴건데
        if scores[i] > average: #만약 평균보다 크다면
            cnt += 1 #카운트 해주고
    result = (cnt / students) * 100
    print(f'{result:.3f}%')