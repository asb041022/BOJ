'''
1 : 집-학교 => hs
2 : 학교-PC방 => sp
3 : PC방-학원 => pa
4 : 학원-집 => ah
총 이동시간 => 1분 이상, 59분 59초 이하
'''

hs = int(input())
sp = int(input())
pa = int(input())
ah = int(input())

all_t = hs + sp + pa + ah
print(all_t//60)
print(all_t%60)

