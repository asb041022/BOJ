'''
변하는게 뭐가있을까? 달팽이 위치 / 날짜
만약 hegiht > a => 낮 밤 계산 필요
만약 hegiht < a => 하루면 ㄱㅊ
만약 hegiht = a => 하루라고 출력
여기서 문제는? height > a

'''
#1차 시도
# a, b, height = map(int, input().split()) #a = + / b = - / height = 나무 높이
# snail = 0
# day = 0

# while True:
#     day += 1
#     height += a
#     if snail == height:
#         print(day)
#         break
#     height -= b


a, b, v = map(int, input().split())
count = (v-b) / (a-b)
print(int(count) if count == int(count) else int(count)+1)
