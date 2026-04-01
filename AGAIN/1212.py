# 8진수 => 2진수 변환

num8 = int(input())

for i in range(num8):
    if i//4 == 1:
        pos3 = 1
    else:
        pos3 = 0
        if (i % 4)//2 ==1:
            pos2 = 1
        else:
            pos2 = 0
            if (i % 4)%2 == 1:
                pos1 = 1
            else:
                pos1 = 0
print(pos3,pos2,pos1)