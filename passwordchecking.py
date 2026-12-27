password = "12345"

attempts = 0

while attempts < 3:
    user_password = input("Enter your password: ")

    if user_password == password:
        print("Login Successful! Welcome.")
        break

    else:
        attempts = attempts + 1
        print("Incorrect password!")

if attempts == 3:
    print("Access Denied! You have used all 3 attempts.")