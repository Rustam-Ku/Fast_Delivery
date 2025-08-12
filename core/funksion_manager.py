from database.connect_database import execute_query,fetchall_query,fetchone_query

class UsersManager:
    def __init__(self,type, name=None, password=None):
        if type not in ["couryer", "restoran"]:
            raise ValueError("Type must be 'couryer' or 'restoran'")
        self.name = name
        self.password = password
        self.type = type

    def add_couryers(self):
        self.name = input("Enter courier's name: ")
        self.password = input("Enter password: ")
        phone_number = input("Enter couryer's phone number: ")
        couryers_insert_query = """
            INSERT INTO couryers (name, password,phone_number) VALUES (%s, %s, %s)
        """
        execute_query(couryers_insert_query, (self.name, self.password,phone_number,))
        print(f"'{self.name}' successfully added!")

    def add_restorans(self):
        self.name = input("Enter restaurant's name: ")
        self.password = input("Enter password: ")
        restorans_insert_query = """
            INSERT INTO restorans (name, password) VALUES (%s, %s)
        """
        execute_query(restorans_insert_query, (self.name, self.password))
        print(f"'{self.name}' successfully added!")

    def show_users(self):
        query = "SELECT * FROM users;"
        users = fetchall_query(query)
        if not users:
            print("No users found.")
            return []
        for i in users:
            print(i)
        return users

    def show_couryers(self):
        query = "SELECT * FROM couryers;"
        couryers = fetchall_query(query)
        if not couryers:
            print("No couriers found.")
            return []
        for i in couryers:
            print(i)
        return couryers

        
    def show_restorans(self):
        query = """
        SELECT * FROM restorans;
        """
        restorans = fetchall_query(query)
        if not restorans:
            print("No restorans found.")
            return []
        else:
            for i in restorans:
                print(i)
            return restorans
    
    def update_couryers(self):
        couriers = self.show_couryers()
        if couriers:
            courier_id = input("Enter the courier's ID: ")
            query = "SELECT * FROM couryers WHERE id = %s"
            
            while True:
                row = fetchone_query(query, (courier_id,))
                if not row:
                    print("Courier not found.")
                    break
                print(row)
                
                print("""
                1.Name
                2.Password
                3.Log out
                """)
                option = input("Enter what you want to change: ")
                if option == "1":
                    new_name = input("Enter new name: ")
                    execute_query("UPDATE couryers SET name = %s WHERE id = %s", (new_name, courier_id))
                elif option == "2":
                    new_password = input("Enter new password: ")
                    execute_query("UPDATE couryers SET password = %s WHERE id = %s", (new_password, courier_id))
                elif option == "3":
                    break
                else:
                    print("Invalid choice, try again.")



    def update_restorans(self):
            restorans = self.show_restorans()
            if restorans:
                restorans_id = input("Enter the restorans ID: ")
                query = """
                SELECT * FROM restorans WHERE id = %s;
                """ 

                while True:
                    
                    row = fetchone_query(query,(restorans_id,))
                    if not row:
                        print("Restorans not found")
                    else:
                        print(row)
                    
                    print("""
                    1.Name
                    2.Password
                    3.Log out
                    """)
                    option = input("Enter what you want to change: ")
                    if option in ["1","2","3"]:
                        if option == "1":
                            new_name = input("Enter new name: ")
                            query = "UPDATE restorans SET name = %s WHERE id = %s"
                            execute_query(query, (new_name, restorans_id,))

                        if option == "2":
                            new_password = input("Enter new password: ")
                            query =  """
                        UPDATE restorans SET password = %s WHERE id = %s;
                        """
                            execute_query(query,(new_password,restorans_id,))
                        if option == "3":
                            break
                    else:
                        print("Invalid choice, try again")

    def delete_users(self):
        while True:
            print("""
        1.Delete Users
        2.Delete Couryers
        3.Delete Restorans
        4.Back
        """)
            option = input("Enter your option: ")
            if option in ["1","2","3","4"]:
                    if option == "1":
                        if self.show_users():
                           user_id = input("Enter the users's ID: ")

                           query = """
                           DELETE FROM users WHERE id = %s; 
                            """
                           execute_query(query,(user_id,))

                    if option == "2":
                        if self.show_couryers():
                           courier_id = input("Enter the courier's ID: ")

                           query = """
                           DELETE FROM couryers WHERE id = %s; 
                            """
                           execute_query(query,(courier_id,))

                    if option == "3":
                        if self.show_restorans():
                           restoran_id = input("Enter the restoran's ID: ")

                           query = """
                           DELETE FROM restorans WHERE id = %s; 
                            """
                           execute_query(query,(restoran_id,))

                    if option == "4":
                        break
            else:
                print("Invalid choice, try again")




