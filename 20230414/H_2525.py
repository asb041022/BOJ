# h, m = map(int, input().split()) #현재 시간
# t = int(input()) #필요한 시간(분)
# m_sum = m + t

# if (m + t) >= 60:
#     if h < 23:
#         h += 1
#         m = (m+t) - 60
#     else:
#         h == 0
#         m = (m+t) - 60
#     print(h, m)
# else:
#     print(h, m + t)

h, m = map(int, input().split())  # 현재 시간
t = int(input())  # 필요한 시간(분)
m_sum = m + t

if m_sum >= 60:
    h += m_sum // 60
    m = m_sum % 60
    if h > 23:
        h = h % 24
else:
    m = m_sum

print(h, m)