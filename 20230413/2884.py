'''
(h*60)+m = m_time (시간을 분으로 표현)
m_time//60 = 몫 = 시간
m_time%60 = 나머지 = 분
if 몫 > 24 => 0 0에 나머지를 더하는거로 초기화
'''
#1차시도
'''
h, m = map(int, input().split()) #현재 설정 시간

m_time = (h*60) + m
h_result = m_time//60
m_result = m_time%60

if h_result > 24:
    print(h_result-24, m_result)
else:
    print(h_result, m_result)
'''

h, m = map(int, input().split())

#h값이 바뀔때 = m이 45보다 작을때 = 그때를 기준으로 if?
if m >= 45:
    print(h, m-45)
else: # m < 45 => h에서 1을 빼줘야하는데... 00일때는 어쩌냐
    if h == 0:
        h = 23
        m += 60
    else:
        h -= 1
        m += 60
    print(h, m-45)