'''
첫줄 : 대소문자 단어 => str
가장 많이 사용된 알파벳 => 개수 카운트?
대문자로????????????????????????????????
많이 사용한 알파벳이 여러개임 => ?
'''

#if () => 가장 많은 알파벳이 있으면... print(대문자로 출력)
#else: print("?")

c = list(input()) #단어 받기 / 하나씩 봐야하니 list로 받아줘

for i in range(len(c)): #length => 단어 길이만큼 돌려준다
    c[i] = c[i].upper() #upper => 대문자로 바꿔줌
'''알파벳을 모두 대문자로 바꿔줌'''

uc = list(set(c)) #중복이 없는 list로 새로운 변수를 둠 / set => 중복을 제거해줌
'''알파벳의 중복을 없애줌'''

cnt_list = [] #빈 리스트 하나 더 생성

for x in uc:
    cnt = c.count(x) #cnt = 각 알파벳이 몇번씩 들어갔는지 숫자를 세줌
    cnt_list.append(cnt) #센 숫자를 앞서 만들었던 빈 리스트에 넣어주기 시작

#최대값의 갯수에 따라 출력문이 달라져야함 => if
if cnt_list.count(max(cnt_list)) > 1:
    print('?')
else:
    max_index = cnt_list.index(max(cnt_list))
    print(uc[max_index])




