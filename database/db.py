import os
import psycopg2

def conectar():
  
    # Forzar codificación del cliente a UTF-8 (mitiga issues de libpq en Windows)
    os.environ["PGCLIENTENCODING"] = "UTF8"

    try:
        conn = psycopg2.connect(
            dbname="Chatbot",          
            user="postgres",
            password="admin",  
            host="127.0.0.1",       
            port=5432,
            options='-c client_encoding=UTF8'  
        )
        return conn
    except Exception as e:
        print("❌ Error al conectar a la base de datos:", repr(e))
        return None

def buscar_usuario_por_documento(documento: str):
    if not documento or not isinstance(documento, str):
        return None
    doc = documento.strip()
    conn = conectar()
    if not conn:
        return None

    try:
        cur = conn.cursor()
        cur.execute("SELECT nombre FROM usuarios WHERE documento = %s", (doc,))
        row = cur.fetchone()
        return row[0] if row else None
    except Exception as e:
        print("❌ Error en la consulta:", repr(e))
        return None
    finally:
        try:
            conn.close()
        except Exception:
            pass