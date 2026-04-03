import psycopg2

def get_connection():
    try:
        
        conn = psycopg2.connect(
            dbname="phonebook_db",
            user="postgres",
            password="arsene_456",
            host="localhost",
            port="5432"
        )
        
        conn.set_client_encoding('UTF8')
        return conn
    except Exception as e:
        
        print(f"DEBUG: Ошибка подключения: {e}")
        return None