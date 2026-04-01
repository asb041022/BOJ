'''
각 주스의 양 / 칵테일을 만드는데 필요한 비율 입력받고
남는 값을 각각 출력
'''
a, b, c = map(int, input().split())
i, j, k = map(int, input().split())

m_result = min(a/i, b/j, c/k)

print(a - i * m_result, b - j * m_result, c - k * m_result)