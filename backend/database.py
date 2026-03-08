import sqlite3
import os

# La ruta donde se guardará el archivo de la base de datos
DB_PATH = os.path.join(os.path.dirname(__file__), 'smart_gate.db')

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    """Crea las tablas necesarias para el sistema."""
    conn = get_connection()
    cursor = conn.cursor()
    # Tabla de vehículos autorizados
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS authorized_vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plate TEXT UNIQUE NOT NULL,
            owner_name TEXT NOT NULL,
            active INTEGER DEFAULT 1
        )
    ''')
    # Tabla para registrar las entradas (Logs)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS access_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            plate TEXT,
            timestamp DATETIME DEFAULT (datetime('now', 'localtime'))
        )
    ''')
    conn.commit()
    conn.close()

def add_vehicle(plate, owner):
    """Insertar un nuevo vehículo."""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO authorized_vehicles (plate, owner_name) VALUES (?, ?)", 
            (plate.replace(" ", "").upper(), owner)
        )
        conn.commit()
        conn.close()
        print(f"Vehículo {plate} de {owner} añadido.")
        return True
    except sqlite3.IntegrityError:
        print(f"⚠️ La matrícula {plate} ya está registrada.")
        return False

def check_plate(plate):
    """Consulta rápida para el sistema de IA."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT owner_name FROM authorized_vehicles WHERE plate = ? AND active = 1", 
        (plate.replace(" ", "").upper(),)
    )
    result = cursor.fetchone()
    conn.close()
    return result # Devuelve el nombre del dueño o None si no existe

def log_access(name, plate):
    """Guarda un registro de entrada en la base de datos."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO access_logs (name, plate) VALUES (?, ?)", (name, plate))
    conn.commit()
    conn.close()
    print(f"📝 Registro guardado en DB: {name} ha entrado.")

def delete_vehicle(plate):
    """Elimina permanentemente un vehículo de la base de datos."""
    conn = get_connection()
    cursor = conn.cursor()
    plate = plate.replace(" ", "").upper()
    cursor.execute("DELETE FROM authorized_vehicles WHERE plate = ?", (plate,))
    if cursor.rowcount > 0:
        print(f"Vehículo con matrícula {plate} eliminado definitivamente.")
    else:
        print(f"No se encontró la matrícula {plate} para eliminar.")
    conn.commit()
    conn.close()

def deactivate_vehicle(plate):
    """Desactiva el acceso sin borrar los datos (cambia active a 0)."""
    conn = get_connection()
    cursor = conn.cursor()
    plate = plate.replace(" ", "").upper()
    cursor.execute("UPDATE authorized_vehicles SET active = 0 WHERE plate = ?", (plate,))
    if cursor.rowcount > 0:
        print(f"Acceso denegado para la matrícula {plate} (Desactivado).")
    else:
        print(f"No se encontró la matrícula {plate}.")
    conn.commit()
    conn.close()

def show_recent_logs():
    """Muestra los últimos 10 accesos registrados."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, plate, timestamp FROM access_logs ORDER BY timestamp DESC LIMIT 10")
    logs = cursor.fetchall()
    conn.close()
    
    print("\n--- ÚLTIMOS ACCESOS AL GARAJE ---")
    for log in logs:
        print(f"🕒 {log[2]} | 🚗 {log[1]} | 👤 {log[0]}")

# --- Bloque de ejecución para configurar todo ---
if __name__ == "__main__":
    init_db()  # Crea las tablas

    #delete_vehicle("1234ABC")
    # add_vehicle("0000MMM", "User2")