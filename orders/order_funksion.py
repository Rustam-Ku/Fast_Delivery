from  database.connect_database import execute_query, fetchone_query,fetchall_query
from auth.current_user import Current_User

class Orders_Manager:
    def __init__(self, product_id, user_id):
        self.product_id = product_id
        self.user_id = Current_User(user_id).get_user() 
    def add_order(self):
        users_quantity = int(input("Enter the quantity you want to order: "))
        query = "SELECT restaurant_id, quantity, price FROM products WHERE id = %s;"
        product = fetchone_query(query, (self.product_id,))

        if product:
            restaurant_id, products_quantity, price = product

            if products_quantity >= users_quantity:
                update_query = "UPDATE products SET quantity = quantity - %s WHERE id = %s;"
                execute_query(update_query, (users_quantity, self.product_id))

                total_price = price * users_quantity
                orders_insert_query = """
                    INSERT INTO orders (restaurant_id, user_id, product_id, total_price,status)
                    VALUES (%s, %s, %s, %s, %s)
                """
                execute_query(orders_insert_query, (restaurant_id, self.user_id, self.product_id, total_price,'progressing',))
                print("Order progressing!")
            else:
                print("Not enough product")
        else:
            print("Product not available!")

    def show_my_orders(self):
        orders_query = "SELECT * FROM orders WHERE user_id = %s;"
        orders = fetchall_query(orders_query, (self.user_id,))

        if orders:
            for order in orders:
                courier_id = order[3]  
                courier_name = None
                courier_phone = None

                if courier_id:
                    courier_query = "SELECT name, phone_number FROM couriers WHERE id = %s;"
                    courier = fetchone_query(courier_query, (courier_id,))
                    if courier:
                        courier_name = courier[0]
                        courier_phone = courier[1]

                print(f"Order ID: {order[0]}, Product ID: {order[3]}, Total Price: {order[4]}, Status: {order[5]}, Courier: (name: {courier_name}, number: {courier_phone})")
        else:
            print("You have no orders.")

    def show_orders(self,couryer_id):
        orders_query = "SELECT * FROM orders;"
        orders = fetchall_query(orders_query)
        if orders:
            order_id = input("Enter order id: ")
            if order_id:
                accept_query = "INSERT INTO values couryer_id = %s;"
                execute_query(accept_query,couryer_id)
                update_query = "UPDATE orders SET satatus = 'order_on_couryer' WHERE id = %s;"
                execute_query(update_query,(order_id,))
            else:
                return None
        else:
            print("NO Orders")
            return None


    

