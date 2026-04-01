'''
https://www.acmicpc.net/problem/2755

+,0,- A~D,F : 총 13개

입력:
    첫줄 : 과목 수
    둘째줄 : 과목명(알파벳 소문자 + 숫자, _), 학점(1 <= 학점 <= 3), 성적
출력:
    소수점 둘째짜리까지 출력
'''
dic = {"A+": 4.3, "A0": 4.0, "A-": 3.7, "B+": 3.3, "B0": 3.0, "B-": 2.7, "C+": 2.3, "C0": 2.0, "C-": 1.7, "D+": 1.3, "D0": 1.0, "D-": 0.7, "F": 0.0}
n = int(input()) #과목 수
score = [] * n
grade = [] * n
result = []

for i in range(1, n+1):
    sub_scr_grd = input().split()
    score.append(int(sub_scr_grd[1]))
    grade.append(dic[sub_scr_grd[2]])
    
for i in range(0,len(grade)):
    result.append(score[i]*grade[i])
r_sum = sum(result) / sum(score)

str_By = str(r_sum) 
if int(str_By[3]) <= 9 and int(str_By[3]) >= 5:
    print()
    


