'''
5명을 입력받고 FBI 찾기
대문자 숫자 대시(-)로 이루어짐
몇번째인지 오름차순으로 공백 구분해 출력
없으면? HE COT AWAY! 출력
'''
count = []

for i in range(1, 5+1, 1):
    word = input()
    if "FBI" in word:
        count.append(i)
if count:
    print(' '.join(map(str, count)))
else:
    print("HE GOT AWAY!")
