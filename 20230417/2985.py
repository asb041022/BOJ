'''
= + - * / 사용
입력 : 첫줄 = 정수 3개
출력 : 원래 등식 포함해서 입력
'''
'''
a, b, c = map(int, input().split())

if a + b == c:
    print("%d+%d=%d" %(a, b, c))
elif a - b == c:
    print("%d-%d=%d" %(a, b, c))
elif a*b == c:
    print("%d*%d=%d" %(a, b, c))
elif a/b == c:
    print("%d/%d=%d" %(a, b, c))
elif a == b + c:
    print("%d=%d+%d" %(a, b, c))
elif a == b - c:
    print("%d=%d-%d" %(a, b, c))
elif a == b*c:
    print("%d=%d*%d" %(a, b, c))
elif b !=0 and a == b/c:
    print("%d=%d/%d" %(a, b, a))
'''

a, b, c = map(int, input().split())

if a + b == c:
    print("%d+%d=%d" % (a, b, c))
elif a - b == c:
    print("%d-%d=%d" % (a, b, c))
elif a * b == c:
    print("%d*%d=%d" % (a, b, c))
elif a / b == c:
    print("%d/%d=%d" % (a, b, c))
elif a == b + c:
    print("%d=%d+%d" % (a, b, c))
elif a == b - c:
    print("%d=%d-%d" % (a, b, c))
elif a == b * c:
    print("%d=%d*%d" % (a, b, c))
elif b != 0 and a == b / c:
    print("%d=%d/%d" % (a, b, c))