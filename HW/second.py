'''
1. 학생 이름, 학번, 전화번호 입력받기 (각각 str, int, int 형식으로 받으면 될듯?)
1-1. 입력받은 후 성공적으로 저장되었다는 멘트 출력
2. 학생 이름으로 검색시 학번과 전화번호가 출력되어야함
3. 모든 학생의 정보를 출력하도록
'''

'''
학생 정보 저장 + 저장한 값을 처리해야하네? 흠...
우선 빈 깡통 하나를 만들고 거기에 정보를 다 집어넣어!
함수는 정보를 입력받는 함수 + 검색함수 + 전체열람함수 + 이걸 선택해서 전체적으로 돌리는 큰 틀 하나 정도가 필요하려나?
'''
student_info = {} #empty dictionary

#add student info
def add_student_info():
    student_id = input("Enter the student ID: ")
    name = input("Enter the name: ")
    phone_number = input("Enter the phone number: ")
    # while True:
    #     if len(phone_number < 11):
    #         print("It's not a valid phone number")
    #         print("Plese make sure you have entered - mark")
    #     else:
    #         break

    student_info[name] = {'ID': student_id, 'Phone': phone_number}
    print(f"Student {name} added!")
#search student info
def search_student_info():
    name = input("Enter the name: ")
    if name in student_info:
        info = student_info[name]
        print(f"Name: {name}, ID: {info['ID']}, Phone: {info['Phone']}")
    else:
        print("Student not founded.")

#print all student information
def view_all_student_info():
    print("All student information:")
    for name, info in student_info.items():
        print(f"Name: {name}, ID: {info['ID']}, Phone: {info['Phone']}")

#while loop
while True:
    print("-KENTECH Student information management program-")
    print("1. Add student information")
    print("2. Search student (by name)")
    print("3. View all student information")
    print("4. Exit")
    
    choice = input("Enter a number to select task: ") 
    
    if choice == '1':
        add_student_info()
    elif choice == '2':
        search_student_info()
    elif choice == '3':
        view_all_student_info()
    elif choice == '4':
        print("Exit")
        break
    else:
        print("Incorrect input. Please enter 1, 2, 3, or 4.")











