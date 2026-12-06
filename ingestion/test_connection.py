import psycopg
import dotenv
import os
import getpass

dotenv.load_dotenv()
print("Loaded .env path:", dotenv.find_dotenv())

postgres_db = os.getenv("POSTGRES_DB")
postgres_user = os.getenv("POSTGRES_USER")
postgres_password = os.getenv("POSTGRES_PASSWORD")

def test_connection():
    try:
        conn = psycopg.connect(
            host="127.0.0.1",
            dbname=postgres_db,
            user=postgres_user,
            password=postgres_password,
            port=5433
        )
        print("Connection successful!")
        
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            db_version = cur.fetchone()
            print(f"Database version: {db_version[0]}")
            
        conn.close()
    except psycopg.Error as e:
        print(f"Error connecting to PostgreSQL: {e}")
        
        
if __name__ == "__main__":
    test_connection()