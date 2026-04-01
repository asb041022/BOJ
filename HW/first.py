def count_ordered_alphabets(input_str):
    alphabet = [chr(i) for i in range(ord('a'),ord('z')+1)]
    user_list = list(user_input)
    count = 0
    
    for i in range(len(input_str)):
        if user_list[i] == alphabet[i]:
            count += 1
    return count

while True:
    user_input = input("Enter input: ")
    if user_input == "exit":
        break
    result = count_ordered_alphabets(user_input)
    print(f"Matched: {result}")
