#userlar uchun table
users_insert_query = """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE,
        password TEXT NOT NULL,
        is_active BOOLEAN DEFAULT FALSE,
        is_login BOOLEAN DEFAULT FALSE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

#curyerlar uchun table
couryers_insert_query = """
    CREATE TABLE IF NOT EXISTS couryers (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        password VARCHAR(20) NOT NULL,
        phone_number VARCHAR(13) NOT NULL UNIQUE,
        is_login BOOLEAN DEFAULT FALSE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

#restoranlar uchun table
restorans_insert_query = """
    CREATE TABLE IF NOT EXISTS restorans (
        id SERIAL PRIMARY KEY,
        name VARCHAR(100) NOT NULL UNIQUE,
        password VARCHAR(20) NOT NULL,
        is_login BOOLEAN DEFAULT FALSE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

#restoranlar mahsulotlari uchun table
products_insert_query = """
    CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    restorans_id INT NOT NULL,
    name VARCHAR(100) NOT NULL UNIQUE,
    price NUMERIC(10, 2) NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (restorans_id) REFERENCES restorans(id)
    );
    """

#buyurtmalar uchun table
orders_insert_query = """
    CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    restoran_id INT NOT NULL REFERENCES restorans(id),
    user_id INT NOT NULL REFERENCES users(id),
    couryer_id INT REFERENCES couryers(id),
    product_id INT NOT NULL REFERENCES products(id),
    status VARCHAR(20) DEFAULT 'progressing'
           CHECK (status IN ('progressing', 'order_on_couryer', 'delivered', 'cancelled')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    delivered_at TIMESTAMP
);
    """

#verificatsiya uchun table
verification_code = """
    CREATE TABLE codes (
    id SERIAL PRIMARY KEY,
    code VARCHAR(10) NOT NULL,
    email VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);



"""

