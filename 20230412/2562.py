#1~9줄까지 한줄에 하나의 자연수
#첫째줄에 최댓값 출력, 둘째줄에 몇번째 수인지 출력
##리스트? 리스트 안에 랜덤 9개,,?
nlist= []

for i in range(0, 9):
    nlist.append(int(input()))
    
print(max(nlist)) #변수가 nums인 리스트에서 최대값
print(nlist.index(max(nlist))+1) #리스트에서 몇번째 인덱스인지 확인할때 
'''
list에서 몇번째인지 확인하고 싶을떄 => index
모양 : 리스트변수.index(숫자)
max(변수) => 최대값을 보여줌
list.index() => ()안에가 리스트에서 몇번째에 위치해있는지
'''