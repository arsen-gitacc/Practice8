import psycopg2
from config import load_config

def call_upsert(name, phone):
    """Процедураны CALL арқылы шақыру"""
    config = load_config()
    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute("CALL upsert_contact(%s, %s)", (name, phone))
                conn.commit()
                print(f"{name} сәтті қосылды/жаңартылды.")
    except Exception as e:
        print(f"Қате: {e}")

def search_contacts(pattern):
    """Функцияны SELECT арқылы шақыру"""
    config = load_config()
    try:
        with psycopg2.connect(**config) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM get_contacts_by_pattern(%s)", (pattern,))
                rows = cur.fetchall()
                for row in rows:
                    print(row)
    except Exception as e:
        print(f"Қате: {e}")

# Мысал қолданыс:
if __name__ == "__main__":
    # 1. Жаңа контакт қосу
    call_upsert('Arsen', '87071234567')
    
    # 2. Іздеу
    print("Іздеу нәтижесі:")
    search_contacts('Ars')