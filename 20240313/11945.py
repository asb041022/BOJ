w, h = map(int, input().split())

for _ in range(w):
    line = input()
    reversed_line = line[::-1]  # 역순으로 문자열을 반환
    print(reversed_line)