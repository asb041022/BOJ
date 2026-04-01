# https://www.acmicpc.net/problem/2765

width, roll, time = input().split()
width = float(width)
time = float(time)
roll = int(roll)
cnt = 0

while roll == 0 :
    distance = width*roll
    mph = distance/time
    cnt += 1
    print("Trip #%d : %2f %2f", cnt, distance, mph)
    