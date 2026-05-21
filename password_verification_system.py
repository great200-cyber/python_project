password = "great_ovie"
attempts = 5

hidden_password = password[:3] + "*****" + password[8:]
print(hidden_password)

while attempts > 0:
    user_input = input("Enter Your Password: ")

    if user_input == password:
        print("Welcome Great ✔")
        break
    else:
        attempts -= 1

        if attempts > 0:
             print(f"Incorrect password ❌. You have {attempts} attempts left.")
        else:
            print("Incorrect password ❌. You have been logged out for 10 hours.")