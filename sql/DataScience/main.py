from config.postgresql.config import ping_postgres
from config.postgresql.config import DB
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
def db_connection() -> bool:
    dbcredt = {
        'dbname': "sqldbname",
        'host': "172.17.0.3",
        'port': "5432",
        'user': "sqluser",
        'password': "sqlpassword",
    }

    if(ping_postgres(dbcredt)):
        logging.info("Database connection successful")
        return True
    else:
        logging.error("Database connection failed")
        return False

def create_table():
    db = DB()
    try:
        conn = db.connect()
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id SERIAL PRIMARY KEY,
                name VARCHAR(100),
                department VARCHAR(50),
                salary NUMERIC
            );
        """)
        conn.commit()
        print("✅ Table 'employees' created successfully")
    except Exception as e:
        print("❌ Error creating table:", e)
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()

def insert_data():
    db = DB()
    try:
        conn = db.connect()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO employees (name, department, salary)
            VALUES (%s, %s, %s);
        """, ("John Doe", "Sales", 50000))
        conn.commit()
        print("✅ Data inserted successfully")
    except Exception as e:
        print("❌ Error inserting data:", e)
    finally:
        if cur:
            cur.close()
        if conn:
            conn.close()
    

def main() -> None:

    insert_data()



# Example usage
if __name__ == "__main__":
    main()