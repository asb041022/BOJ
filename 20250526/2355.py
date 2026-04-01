a, b = map(int, input().split())

# 시간  초과
# result = 0
# for i in range(a, b+1):
#     result += i
# print(result)

# 메모리 초과
# result = []
# for i in range(a, b+1):
#     result.append(i)
# print(sum(result))

#가우스 공식
#(a+b)*(b-a+1)*1/2
#가우스 공식 그대로 쓰면 노답 > a,b의 크기에 따라 결정해야함

max_num = max(a,b)
min_num = min(a,b)

sum = (a+b)*(max_num-min_num+1)/2
print(int(sum))

