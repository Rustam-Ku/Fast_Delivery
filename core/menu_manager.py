from core.funksion_manager import UsersManager
from orders.restorans_funksion import Product_Manager
from orders.order_funksion import Orders_Manager
from auth.current_user import Current_User
class Menu():
    def __init__(self):
        pass

    def admin_menu(self):
        while True:
            print("""          
    1. Show Users
    2. Add Users
    3. Update Users
    4. Delete Users
    5. Log out     
                  """)

            choice = input("Enter your choice: ")
            if choice == "1":
                while True:
                    print("""          
        1. Show Users
        2. Show Couryers
        3. Show Restorans
        4. Back     
                    """)
                    option = input("Enter your choice: ")
                    if option == "1":
                        UsersManager().show_users()
                    elif option == "2":
                        UsersManager().show_couryers()
                    elif option == "3":
                        UsersManager().show_restorans()
                    elif option == "4":
                        break
                    else:
                        print("Invalid choice, please try again!\n")
                
            elif choice == "2":
                while True:
                    print("""          
        1. Add Couryers
        2. Add Restorans
        3. Back     
                    """)
                    option = input("Enter your choice: ")
                    if option == "1":
                        UsersManager().add_couryers()
                    elif option == "2":
                        UsersManager().add_restorans()
                    elif option == "3":
                        break
                    else:
                        print("Invalid choice, please try again!\n")

            elif choice == "3":
                while True:
                    print("""          
        1. Update Couryers
        2. Update Restorans
        3. Back     
                    """)
                    option = input("Enter your choice: ")
                    if option == "1":
                        UsersManager().update_couryers()
                    elif option == "2":
                        UsersManager().update_restorans()
                    elif option == "3":
                        break
                    else:
                        print("Invalid choice, please try again!\n")

            elif choice == "4":
                UsersManager().delete_users()
            elif choice == "5":
                break
            else:
                print("Invalid choice, please try again!\n")


    def users_menu(self):
        while True:
            print("""          
    1. Show Orders
    2. Add Orders
    3. Update Informations
    4. Log out     
                  """)

            choice = input("Enter your choice: ")
            if choice == "1":
                Orders_Manager(Current_User(user_id)).show_orders()
            elif choice == "2":
                while True:
                    print("""
        1. Show Restorans
        2. Show Products
        3. Back                                                  
                    """)
                    option = input("Enter your choice: ")
                    if option == "1":
                        UsersManager().show_restorans()
                        restorans_id = int(input(" Enter restoran's id: "))
                        if restorans_id:
                           Product_Manager().show_products(restorans_id)
                           product_id = int(input(" Enter product's id: "))
                           if product_id:
                               Orders_Manager(product_id).add_order()   
                    elif option == "2":
                        Product_Manager().show_products()    
                    elif option == "3":
                        break
                    else:
                        print("Invalid choice, try again")
            elif choice == "3":
                pass
            elif choice == "4":
                print("Goodbye")
                break
            else:
                print("Invalid choice, try again")


    def couryers_menu(self):
        while True:
            print("""          
    1. Show Orders
    2. Log out     
                  """)

            choice = input("Enter your choice: ")
            if choice == "1":
                all_orders = Orders_Manager().show_orders()
                
            elif choice == "2":
                print("Goodbye")
                break
            else:
                print("Invalid choice, try again")


    def restorans_menu(self):
        while True:
            print("""         
    1. Show Orders
    2. Products              
    3. Log out     
                  """)

            choice = input("Enter your choice: ")
            if choice == "1":
                pass
            elif choice == "2":
                while True:
                    print("""
        1. Show Products
        2. Add Products
        3. Delete Products
        4. Back                                                      
                        """)
                    option = input("Enter your choice: ")
                    if option == "1":
                        Product_Manager().show_products()
                    elif option == "2":
                        Product_Manager().add_products()
                    elif option == "3":
                        Product_Manager().delete_products()
                    elif option == "4":
                        break
                    else:
                        print("Invalid choice, try again")
            elif choice == "4":
                print("Goodbye")
                break
            else:
                print("Invalid choice, try again")
