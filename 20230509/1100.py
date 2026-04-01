# for i in range(8): #가로로 8줄
#     for j in range(8): #세로로 8줄
#         chass = input()
#         # print(chass)
#         if "F" in chass:

chess = []
for _ in range(8):
    chess.append(list(map(str, list(input()))))

answer = 0
for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 0:
            if chess[i][j] == 'F':
                answer += 1
print(answer)