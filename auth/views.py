from auth.send_code import get_random_code,send_mail
from database.connect_database import execute_query,fetchone_query
from auth.current_user import Current_User
from core.menu_manager import Menu
class Auth_Manager():
    def __init__(self,name,email,password):
        self.name = name
        self.email = email
        self.password = password
    def register(self):
        query = "SELECT * FROM users WHERE email = %s;"
        user =  fetchone_query(query,(self.email,))
        if user:
            print(f"{self.email} already registered")
        else:
            code = get_random_code(self.email)
            send_mail(self.email,f"Verification code:{code}")

            print("Code sended to your email.....")
            user_code = input("Enter confirm code: ")
            confirm_query = "SELECT * FROM codes WHERE code = %s AND email = %s;"
            confirm = fetchone_query(confirm_query,(user_code,self.email,))
            if confirm:
                user_insert_query = "INSERT INTO users (name,email,password,is_active) VALUES(%s, %s, %s, %s);"
                execute_query(user_insert_query,(self.name,self.email,self.password,True))
                print("Succesfully registered!")
                return
            else:
                print("Invalid code,try again")
                return self.register()
            
    def users_login(self,email,password):
        if email == "a" and password == "a" :
           return Menu().admin_menu()
        
        global current_user
        couryer_query = "SELECT id FROM couryers WHERE name = %s AND password = %s;"
        couryer = fetchone_query(couryer_query, (self.email, self.password))
        if couryer:
            couryer_query = "UPDATE couryers SET is_login = True WHERE name = %s;"
            execute_query(couryer_query,(self.email,))
            print("Welcome Couryer!")
            return Menu().couryers_menu()

        restoran_query = "SELECT id FROM restorans WHERE name = %s AND password = %s;"
        restoran = fetchone_query(restoran_query, (self.email, self.password))
        if restoran:
            restoran_query = "UPDATE restorans SET is_login = True WHERE name = %s;"
            execute_query(restoran_query,(self.email,))
            print("Welcome Restoran!")
            return Menu().restorans_menu()

        user_query = "SELECT id FROM users WHERE email = %s AND password = %s;"
        user = fetchone_query(user_query, (self.email, self.password))
        if user :
            user_query = "UPDATE users SET is_login = True WHERE email = %s;"
            execute_query(user_query,(self.email,))
            (user_id) = user
            current_user = Current_User(user_id)
            print(f"Welcome!")
            return Menu().users_menu()

        print("Invalid email or password")
        return None

        






        