# import sys

# t = int(sys.stdin.readline())
# for i in range (1, t):
#     a,b = map(int, sys.stdin.readline().rstrip().split())
#     sys.stdout.write(a+b)

import sys

t = int(sys.stdin.readline())
result = []
for i in range (t):
    a,b = map(int, sys.stdin.readline().rstrip().split())
    result.append(str(a+b))

sys.stdout.write("\n".join(result) + "\n")