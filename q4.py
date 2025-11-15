correct_password = "python123"
user_input = input("Enter the password: ")
while user_input != correct_password:
    print("Wrong password, try again.")
    user_input = input("Enter the password: ")
else:
    print("Password accepted!")