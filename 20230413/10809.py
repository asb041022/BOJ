w_list = list(str(input()))
alp = "abcdefghijklmnopqrstuvwxyz"

for i in alp:
    if i in w_list:
        print(w_list.index(i), end=' ')
    else:
        print(-1, end=' ')