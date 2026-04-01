'''
c1 d2 e2 f4 g5 a6 b7 c8

1-8 = ascending
8-1 = descending
그 외 = mixed

입력 : 8개의 숫자
출력 : 8개의 문자가 어떤 종류로 나열되어있는지
'''
#list를 써야할까?
#조건문 if-ascending elif-descending else-mixed 처리

nlist = list(map(int, input().split()))

if nlist == [1,2,3,4,5,6,7,8]:
    print("ascending")
elif nlist == [8,7,6,5,4,3,2,1]:
    print("descending")
else:
    print("mixed")


#sorted 함수?
#sorted(reverse=True)?

nlist = list(map(int, input().split()))

if nlist == sorted(nlist):
    print("ascending")
elif nlist == sorted(nlist, reverse=True):
    print("descending")
else:
    print("mixed")