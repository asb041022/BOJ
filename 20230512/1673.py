import sys

while 1:
    try:
        n, k = map(int,sys.stdin.readline().split()) 
        chicken = n
        stamp = n # 도장의 개수
        bonus = 0  
        while 1:
            bonus = (stamp // k)        # 도장으로 주문할 수 있는 서비스 치킨의 수
            stamp = stamp - (bonus * k) # 도장으로 서비스 치킨을 주문한 후 남은 스탬프 수
            chicken = chicken + bonus   # 먹은 총 치킨의 수
            stamp = stamp + bonus       # 서비스 치킨으로 인해 추가된 도장의 수
            if bonus < 1 :              # 서비스치킨이 1보다 작아질 때 까지 반복
                break
        print(chicken)
    except:
        break
    
'''
import sys

for i in sys.stdin.readlines():
    n,k=map(int,i.strip().split())
    t=0
    r=0
    while n>=k:
        t=n//k
        r+=k*t
        n=n%k+t
    r+=n
    print(r)
'''