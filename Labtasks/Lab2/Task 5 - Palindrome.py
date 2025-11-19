user_input = input("Write a word bud:")
user_input_list = []
user_input_list_reversed = []


user_input_formatted_forward = user_input.lower().split()
user_input_list.append(user_input_formatted_forward)
user_input_formatted_backward = user_input[::-1].lower().split()
user_input_list_reversed.append(user_input_formatted_backward)


if user_input_list_reversed == user_input_list:
    print("Yay! It's a palindrome.")
else:
    print("Sorry, that's not a palindrome.")

