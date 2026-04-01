# client = str(input())
# doctor = str(input())

# c_list = list(client)
# d_list = list(doctor)

# for i in range(len(client)):
#     if c_list[i] == d_list[i]:
#         print("go")
#     else:
#         print("no")
        
# client = input()
# doctor = input()

# if client == doctor:
#     print("go")
# else:
#     print("no")

client = input()
doctor = input()
print("no" if len(client) < len(doctor) else "go")