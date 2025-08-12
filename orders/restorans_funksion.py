from database.connect_database import execute_query,fetchall_query,fetchone_query 
from core.menu_manager import Menu
class Product_Manager():
    def __init__(self,name,price,quantity,restoran_id):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.restoran_id = restoran_id

    def add_products(self):
        self.name = input("Enter products's name: ")
        self.price = input("Enter product's price: ")
        self.quantity = input("Enter product's quantity: ")
        products_insert_query = """
            INSERT INTO products (name, price, quantity) VALUES (%s, %s, %s)
        """
        execute_query(products_insert_query, (self.name, self.price, self.quantity))
        print(f"'{self.name}' successfully added!")

    def show_products(self):
        # core/menu_manager.py
        from core.menu_manager import restoran_id

        if self.restoran_id:
           query = "SELECT * FROM products WHERE restorans_id = %s;"
           products = fetchall_query(query,(restoran_id,))
        else:
           query = "SELECT * FROM products"
           products = execute_query(query)
        if not products:
            print("No products found.")
            return []
        for i in products:
            print(i)
        return products
    
    def delete_products(self):
        if self.show_products():
            product_id = input("Enter the product's ID: ")

            query = """
                    DELETE FROM products WHERE id = %s; 
                    """
            execute_query(query,(product_id,))

            print("Successfully deleted!")
        else:
            return None