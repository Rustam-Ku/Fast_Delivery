from auth.views import Auth_Manager
def main_menu():
    while True:
        print("""------ Welcome to Fast_Delivery ------
          
1. Register
2. Login
3. Exit""")

        choice = input("Enter your choice: ")
        if choice == "1":
            name = input("Enter your name : ")
            email = input("Enter your email: ")
            password = input("Enter your password: ")
            Auth_Manager(name=name,email=email,password=password).register()
        elif choice == "2":
            email = input("Enter name or email: ")
            password = input("Enter your password: ")
            Auth_Manager(name=None,email=email,password=password).users_login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please try again!\n")


if __name__ == '__main__':
    main_menu()