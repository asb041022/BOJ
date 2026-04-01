# 총 카드수 n개
# o는 m개 x는n-m개가 앞에 써져있음

# 뒤에 O를 k개 x를 n-k개 쓰려함

# n=4이면 m은 3개 k는 2개
# o는 3개 x는 1개가 앞면에 써져있음
# o를 2개 x를 2개 뒤에다 쓸거
# o에서 2개 x에서 1개

# n=10이면 m은 0개 k는 10개
# o는 0개 x는 10개가 앞면에 써져있음
# o를 10개 x를 0개 뒤에다 쓸거
# 0개

# n=7이면 m은 5개 k는 2개
# o는 5개 x는 2개가 앞면에 써져있음
# o를 2개 x를 5개 뒤에다 쓸거
# 0에서 2개 x에서 2개

n,m,k = map(int, input().split())

front_o = m
front_x = n-m
back_o = k
back_x = n-k

answer_o = min(front_o,back_o)
answer_x = min(front_x,back_x)
print(answer_o+answer_x)



