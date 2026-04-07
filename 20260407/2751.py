#run time error
# import sys

# n = int(input())
# num_list = []

# for _ in range(n):
#     num_list.append(int(input()))

# num_list.sort()

# for i in num_list:
#     print(i)

#정답
import sys

n = int(input())
num_list = []

for _ in range(n):
    num_list.append(int(sys.stdin.readline()))

num_list.sort()

for i in num_list:
    print(i)
