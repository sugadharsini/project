"""
Stadium Ticket Booking Database Creation Script
Complete Database Setup with Sample Data
WAMP/XAMPP Server Compatible (MySQL, utf8)
"""

import mysql.connector
from datetime import datetime

# ============================
# DATABASE CONFIGURATION
# ============================
DB_HOST = 'localhost'
DB_USER = 'root'
DB_PASSWORD = ''          # WAMP/XAMPP default password
DB_NAME = 'stadiumbook'


# ============================
# CREATE DATABASE
# ============================
def create_database():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            charset='utf8'
        )
        cursor = conn.cursor()

        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS {DB_NAME} "
            "CHARACTER SET utf8 COLLATE utf8_general_ci"
        )

        print(f"✅ Database '{DB_NAME}' created successfully")

        cursor.close()
        conn.close()
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error creating database: {e}")
        return False


# ============================
# CREATE TABLES
# ============================
def create_tables():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8'
        )
        cursor = conn.cursor()

        # ================= ADMIN TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            uname VARCHAR(10) NOT NULL,
            password VARCHAR(10) NOT NULL
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8
        """)

        # ================= USER REGISTRATION TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS regtb (
            id INT(10) NOT NULL AUTO_INCREMENT,
            name VARCHAR(50) NOT NULL,
            gender VARCHAR(50) NOT NULL,
            age VARCHAR(50) NOT NULL,
            email VARCHAR(50) NOT NULL,
            phone VARCHAR(50) NOT NULL,
            loc VARCHAR(50) NOT NULL,
            address VARCHAR(50) NOT NULL,
            uname VARCHAR(50) NOT NULL,
            password VARCHAR(50) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        # ================= STADIUM TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS stadium (
            id INT(10) NOT NULL AUTO_INCREMENT,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) NOT NULL,
            phone VARCHAR(10) NOT NULL,
            address VARCHAR(100) NOT NULL,
            uname VARCHAR(10) NOT NULL,
            password VARCHAR(10) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        # ================= SEAT DETAILS TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS addseat (
            id INT(10) NOT NULL AUTO_INCREMENT,
            mname VARCHAR(100) NOT NULL,
            date VARCHAR(50) NOT NULL,
            sname VARCHAR(100) NOT NULL,
            stype VARCHAR(50) NOT NULL,
            seat VARCHAR(50) NOT NULL,
            price VARCHAR(50) NOT NULL,
            details VARCHAR(200) NOT NULL,
            sid VARCHAR(50) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        # ================= SEAT BOOKING TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS booking (
            id INT(10) NOT NULL AUTO_INCREMENT,
            sid VARCHAR(50) NOT NULL,
            sname VARCHAR(100) NOT NULL,
            stype VARCHAR(50) NOT NULL,
            price VARCHAR(50) NOT NULL,
            date VARCHAR(50) NOT NULL,
            seat VARCHAR(50) NOT NULL,
            amount VARCHAR(50) NOT NULL,
            uname VARCHAR(50) NOT NULL,
            phone VARCHAR(50) NOT NULL,
            address VARCHAR(100) NOT NULL,
            status VARCHAR(10) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        # ================= PARKING BOOKING TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS booking1 (
            id INT(10) NOT NULL AUTO_INCREMENT,
            sid VARCHAR(50) NOT NULL,
            sname VARCHAR(100) NOT NULL,
            stype VARCHAR(50) NOT NULL,
            price VARCHAR(50) NOT NULL,
            date VARCHAR(50) NOT NULL,
            qty VARCHAR(50) NOT NULL,
            amount VARCHAR(50) NOT NULL,
            uname VARCHAR(50) NOT NULL,
            phone VARCHAR(50) NOT NULL,
            address VARCHAR(100) NOT NULL,
            status VARCHAR(10) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        # ================= FOOD BOOKING TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS booking2 (
            id INT(10) NOT NULL AUTO_INCREMENT,
            sid VARCHAR(50) NOT NULL,
            sname VARCHAR(100) NOT NULL,
            stype VARCHAR(50) NOT NULL,
            price VARCHAR(50) NOT NULL,
            date VARCHAR(50) NOT NULL,
            qty VARCHAR(50) NOT NULL,
            amount VARCHAR(50) NOT NULL,
            uname VARCHAR(50) NOT NULL,
            phone VARCHAR(50) NOT NULL,
            address VARCHAR(100) NOT NULL,
            status VARCHAR(10) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        # ================= PARKING TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS parking (
            id INT(10) NOT NULL AUTO_INCREMENT,
            sname VARCHAR(100) NOT NULL,
            name VARCHAR(50) NOT NULL,
            slot VARCHAR(50) NOT NULL,
            price VARCHAR(50) NOT NULL,
            details VARCHAR(200) NOT NULL,
            sid VARCHAR(50) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        # ================= FOOD TABLE =================
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS food (
            id INT(10) NOT NULL AUTO_INCREMENT,
            sname VARCHAR(100) NOT NULL,
            name1 VARCHAR(50) NOT NULL,
            name VARCHAR(50) NOT NULL,
            price VARCHAR(50) NOT NULL,
            details VARCHAR(200) NOT NULL,
            sid VARCHAR(50) NOT NULL,
            filename VARCHAR(100) NOT NULL,
            PRIMARY KEY (id)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8 AUTO_INCREMENT=1
        """)

        conn.commit()
        cursor.close()
        conn.close()

        print("✅ All tables created successfully")
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error creating tables: {e}")
        return False


# ============================
# INSERT DEFAULT DATA
# ============================
def insert_default_admin():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8'
        )
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM admin WHERE uname = %s", ("admin",))

        if cursor.fetchone():
            print("ℹ️ Default admin already exists")
        else:
            cursor.execute(
                "INSERT INTO admin (uname, password) VALUES (%s, %s)",
                ("admin", "admin")
            )
            conn.commit()

            print("✅ Default admin created")
            print("   Username : admin")
            print("   Password : admin")

        cursor.close()
        conn.close()
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error inserting admin: {e}")
        return False


def insert_sample_users():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8'
        )
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM regtb")
        count = cursor.fetchone()[0]

        if count > 0:
            print("ℹ️ Sample users already exist")
        else:
            users = [
                ('', 'Rahul Kumar', 'male', '25', 'rahul@example.com', '9876543210', 
                 'Mumbai', '123 Main Street, Mumbai', 'rahul', 'rahul123'),
                ('', 'Priya Sharma', 'female', '23', 'priya@example.com', '9876543211', 
                 'Delhi', '456 Park Avenue, Delhi', 'priya', 'priya123'),
                ('', 'Amit Patel', 'male', '28', 'amit@example.com', '9876543212', 
                 'Bangalore', '789 Tech Park, Bangalore', 'amit', 'amit123'),
            ]

            cursor.executemany("""
                INSERT INTO regtb 
                (id, name, gender, age, email, phone, loc, address, uname, password)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, users)
            
            conn.commit()

            print("✅ Sample users created")
            print(f"   Total: {len(users)} users")

        cursor.close()
        conn.close()
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error inserting users: {e}")
        return False


def insert_sample_stadiums():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8'
        )
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM stadium")
        count = cursor.fetchone()[0]

        if count > 0:
            print("ℹ️ Sample stadiums already exist")
        else:
            stadiums = [
                ('', 'Wankhede Stadium', 'wankhede@stadium.com', '9876543211', 
                 'D Road, Churchgate, Mumbai, Maharashtra 400020', 'wankhede', 'stadium1'),
                ('', 'Eden Gardens', 'eden@stadium.com', '9876543212', 
                 'BBD Bagh, Kolkata, West Bengal 700021', 'eden', 'stadium2'),
                ('', 'M. Chinnaswamy Stadium', 'chinnaswamy@stadium.com', '9876543213', 
                 'MG Road, Bangalore, Karnataka 560001', 'chinnaswamy', 'stadium3'),
                ('', 'Narendra Modi Stadium', 'motera@stadium.com', '9876543214', 
                 'Sabarmati, Ahmedabad, Gujarat 380005', 'motera', 'stadium4'),
            ]

            cursor.executemany("""
                INSERT INTO stadium 
                (id, name, email, phone, address, uname, password)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, stadiums)
            
            conn.commit()

            print("✅ Sample stadiums created")
            print(f"   Total: {len(stadiums)} stadiums")

        cursor.close()
        conn.close()
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error inserting stadiums: {e}")
        return False


def insert_sample_seats():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8'
        )
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM addseat")
        count = cursor.fetchone()[0]

        if count > 0:
            print("ℹ️ Sample seats already exist")
        else:
            seats = [
                ('', 'India vs Australia ODI', '2026-02-15', 'Wankhede Stadium', 'VIP', '50', '5000', 
                 'Premium VIP Seating with AC and complimentary food', '1'),
                ('', 'India vs Australia ODI', '2026-02-15', 'Wankhede Stadium', 'Premium', '100', '3000', 
                 'Premium Seating with good view', '1'),
                ('', 'India vs Australia ODI', '2026-02-15', 'Wankhede Stadium', 'General', '200', '500', 
                 'General Seating', '1'),
                
                ('', 'India vs England Test', '2026-03-20', 'Eden Gardens', 'VIP', '40', '4500', 
                 'VIP Seating with exclusive lounge access', '2'),
                ('', 'India vs England Test', '2026-03-20', 'Eden Gardens', 'General', '300', '400', 
                 'Standard Seating', '2'),
                
                ('', 'IPL 2026 Final', '2026-05-25', 'Wankhede Stadium', 'VIP', '30', '10000', 
                 'Ultimate VIP Experience for IPL Final', '1'),
                ('', 'IPL 2026 Final', '2026-05-25', 'Wankhede Stadium', 'Premium', '80', '6000', 
                 'Premium seats for IPL Final', '1'),
                
                ('', 'T20 World Cup Match', '2026-06-10', 'M. Chinnaswamy Stadium', 'VIP', '35', '8000', 
                 'World Cup VIP Experience', '3'),
                ('', 'T20 World Cup Match', '2026-06-10', 'M. Chinnaswamy Stadium', 'General', '250', '600', 
                 'World Cup General Seating', '3'),
            ]

            cursor.executemany("""
                INSERT INTO addseat 
                (id, mname, date, sname, stype, seat, price, details, sid)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, seats)
            
            conn.commit()

            print("✅ Sample seats created")
            print(f"   Total: {len(seats)} seat entries")

        cursor.close()
        conn.close()
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error inserting seats: {e}")
        return False


def insert_sample_parking():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8'
        )
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM parking")
        count = cursor.fetchone()[0]

        if count > 0:
            print("ℹ️ Sample parking already exists")
        else:
            parking_data = [
                ('', 'Wankhede Stadium', 'Two Wheeler', '50', '50', 'Two wheeler parking near Gate A', '1'),
                ('', 'Wankhede Stadium', 'Four Wheeler', '100', '200', 'Four wheeler parking near Gate B', '1'),
                ('', 'Eden Gardens', 'Two Wheeler', '30', '40', 'Two wheeler parking', '2'),
                ('', 'Eden Gardens', 'Four Wheeler', '80', '180', 'Four wheeler parking', '2'),
                ('', 'M. Chinnaswamy Stadium', 'Two Wheeler', '40', '45', 'Two wheeler parking', '3'),
                ('', 'M. Chinnaswamy Stadium', 'Four Wheeler', '90', '190', 'Four wheeler parking', '3'),
            ]

            cursor.executemany("""
                INSERT INTO parking 
                (id, sname, name, slot, price, details, sid)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, parking_data)
            
            conn.commit()

            print("✅ Sample parking created")
            print(f"   Total: {len(parking_data)} parking entries")

        cursor.close()
        conn.close()
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error inserting parking: {e}")
        return False


def insert_sample_food():
    try:
        conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset='utf8'
        )
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*) FROM food")
        count = cursor.fetchone()[0]

        if count > 0:
            print("ℹ️ Sample food items already exist")
        else:
            food_items = [
                ('', 'Wankhede Stadium', 'Snacks', 'Popcorn', '100', 'Fresh butter popcorn', '1', 'popcorn.jpg'),
                ('', 'Wankhede Stadium', 'Drinks', 'Cold Drink', '80', 'Chilled soft drink', '1', 'colddrink.jpg'),
                ('', 'Wankhede Stadium', 'Fast Food', 'Burger', '150', 'Veg/Non-veg burger', '1', 'burger.jpg'),
                ('', 'Wankhede Stadium', 'Snacks', 'Nachos', '120', 'Nachos with cheese dip', '1', 'nachos.jpg'),
                
                ('', 'Eden Gardens', 'Snacks', 'Samosa', '50', 'Hot samosa', '2', 'samosa.jpg'),
                ('', 'Eden Gardens', 'Drinks', 'Tea', '30', 'Hot tea', '2', 'tea.jpg'),
                ('', 'Eden Gardens', 'Fast Food', 'Pizza Slice', '100', 'Cheese pizza slice', '2', 'pizza.jpg'),
                
                ('', 'M. Chinnaswamy Stadium', 'Snacks', 'French Fries', '90', 'Crispy french fries', '3', 'fries.jpg'),
                ('', 'M. Chinnaswamy Stadium', 'Drinks', 'Juice', '70', 'Fresh fruit juice', '3', 'juice.jpg'),
                ('', 'M. Chinnaswamy Stadium', 'Fast Food', 'Hot Dog', '130', 'Delicious hot dog', '3', 'hotdog.jpg'),
            ]

            cursor.executemany("""
                INSERT INTO food 
                (id, sname, name1, name, price, details, sid, filename)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, food_items)
            
            conn.commit()

            print("✅ Sample food items created")
            print(f"   Total: {len(food_items)} food items")

        cursor.close()
        conn.close()
        return True

    except mysql.connector.Error as e:
        print(f"❌ Error inserting food items: {e}")
        return False


# ============================
# MAIN EXECUTION
# ============================
def main():
    print("=" * 70)
    print(" " * 10 + "STADIUM TICKET BOOKING DATABASE SETUP")
    print("=" * 70)

    print("\n📌 Step 1: Creating database...")
    if not create_database():
        return

    print("\n📌 Step 2: Creating tables...")
    if not create_tables():
        return

    print("\n📌 Step 3: Creating default admin...")
    if not insert_default_admin():
        return

    print("\n📌 Step 4: Creating sample users...")
    if not insert_sample_users():
        return

    print("\n📌 Step 5: Creating sample stadiums...")
    if not insert_sample_stadiums():
        return

    print("\n📌 Step 6: Creating sample seats...")
    if not insert_sample_seats():
        return

    print("\n📌 Step 7: Creating sample parking...")
    if not insert_sample_parking():
        return

    print("\n📌 Step 8: Creating sample food items...")
    if not insert_sample_food():
        return

    print("\n" + "=" * 70)
    print("✅ STADIUM BOOKING DATABASE SETUP COMPLETED SUCCESSFULLY")
    print("=" * 70)
    print("\n📊 Database Summary:")
    print("   Database : stadiumbook")
    print("   Tables   : 9 tables created")
    print("   Admin    : 1 admin account")
    print("   Users    : 3 sample users")
    print("   Stadiums : 4 stadiums")
    print("   Seats    : 9 seat entries")
    print("   Parking  : 6 parking slots")
    print("   Food     : 10 food items")
    
    print("\n🔐 Admin Credentials:")
    print("   Username : admin")
    print("   Password : admin")
    
    print("\n👤 Sample User Credentials:")
    print("   Username : rahul  | Password : rahul123")
    print("   Username : priya  | Password : priya123")
    print("   Username : amit   | Password : amit123")
    
    print("\n🏟️ Stadium Credentials:")
    print("   Username : wankhede     | Password : stadium1")
    print("   Username : eden         | Password : stadium2")
    print("   Username : chinnaswamy  | Password : stadium3")
    print("   Username : motera       | Password : stadium4")
    
    print("\n⚠️ IMPORTANT: Change passwords after first login!")
    print("=" * 70)
    print("\n💬 Your chatbot is now ready with sample data!")
    print("   Try asking: 'Show me available seats'")
    print("=" * 70)


if __name__ == "__main__":
    main()