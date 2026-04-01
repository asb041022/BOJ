n = int(input())

all_scr = 0
full_grd = 0

grade = {'A+':4.3, 'A0':4.0, 'A-':3.7, 'B+':3.3, 'B0':3.0, 'B-':2.7, 
'C+':2.3, 'C0':2.0, 'C-':1.7, 'D+':1.3, 'D0':1.0, 'D-':0.7, 'F':0.0}

for _ in range(n):
    sub, score, myGrade = input().split()
    score = int(score)
    
    all_scr += score * grade[myGrade]
    full_grd += score
    
# print("{:.2f}".format(all_scr/full_grd))
print("%.2f" % (round(all_scr/full_grd + 10**-10, 2)))
    
    

    
    
    