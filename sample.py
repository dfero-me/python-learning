# Get the user's name and print a welcome message
print("Hello, Welcome to the program!")
username = input("Please enter your name: ")
print("Hi, " + username + "! How are you today?")
input("Please specify: ")
print("Great to hear that you are doing well!")
print("Please specify your age: ")
try:
    user_input = input("Enter your age ")
    if not user_input.isdigit():
        print("Please enter a age without decimals!")
    age = int(user_input)
    if age >=18:
        print("Welcome")
    else:
        print("Not eligible")
except ValueError as e:
    print(e)
    exit()
finally:
    print("Program completed successfully!")