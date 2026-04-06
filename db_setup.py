import sqlite3
import random
from datetime import datetime, timedelta

def setup_database():
    conn = sqlite3.connect('enterprise_data.db')
    cursor = conn.cursor()

    # Drop existing tables to ensure clean schema
    cursor.execute('DROP TABLE IF EXISTS sales_transactions')
    cursor.execute('DROP TABLE IF EXISTS products')
    cursor.execute('DROP TABLE IF EXISTS customers')

    # Create Tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            company TEXT,
            industry TEXT,
            region TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            launch_date DATE
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales_transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            product_id INTEGER,
            quantity INTEGER NOT NULL,
            total_amount REAL NOT NULL,
            transaction_date DATE NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    ''')

    # Optional: Clear existing data if re-running
    cursor.execute("DELETE FROM sales_transactions")
    cursor.execute("DELETE FROM products")
    cursor.execute("DELETE FROM customers")

    # Insert Dummy Data - Customers
    customers = [
        ('Alice', 'Smith', 'TechCorp', 'Technology', 'North America'),
        ('Bob', 'Jones', 'BuildIt', 'Construction', 'Europe'),
        ('Charlie', 'Brown', 'HealthPlus', 'Healthcare', 'North America'),
        ('Diana', 'Prince', 'Amazonia', 'Retail', 'South America'),
        ('Evan', 'Wright', 'AeroFlight', 'Aerospace', 'Asia')
    ]
    cursor.executemany('''
        INSERT INTO customers (first_name, last_name, company, industry, region) 
        VALUES (?, ?, ?, ?, ?)
    ''', customers)

    # Insert Dummy Data - Products
    products = [
        ('Cloud Server Basic', 'Infrastructure', 50.00, '2023-01-15'),
        ('Cloud Server Pro', 'Infrastructure', 150.00, '2023-02-01'),
        ('AI Analytics Suite', 'Software', 500.00, '2023-05-20'),
        ('Cybersecurity Module', 'Security', 250.00, '2023-08-10'),
        ('Data Storage 1TB', 'Storage', 20.00, '2022-11-05')
    ]
    cursor.executemany('''
        INSERT INTO products (name, category, price, launch_date) 
        VALUES (?, ?, ?, ?)
    ''', products)

    # Insert Dummy Data - Transactions
    product_prices = {i+1: products[i][2] for i in range(len(products))}
    start_date = datetime.strptime('2023-09-01', '%Y-%m-%d')
    transactions = []
    
    for _ in range(50): # Generate 50 random transactions
        cust_id = random.randint(1, len(customers))
        prod_id = random.randint(1, len(products))
        qty = random.randint(1, 10)
        total = qty * product_prices[prod_id]
        
        # Random date within the last few months
        days_offset = random.randint(0, 180)
        txn_date = (start_date + timedelta(days=days_offset)).strftime('%Y-%m-%d')
        
        status = random.choice(['Completed', 'Completed', 'Completed', 'Refunded', 'Pending'])
        
        transactions.append((cust_id, prod_id, qty, total, txn_date, status))
        
    cursor.executemany('''
        INSERT INTO sales_transactions (customer_id, product_id, quantity, total_amount, transaction_date, status) 
        VALUES (?, ?, ?, ?, ?, ?)
    ''', transactions)

    conn.commit()
    conn.close()
    print("Database 'enterprise_data.db' successfully created and populated with realistic sample data!")

if __name__ == '__main__':
    setup_database()
