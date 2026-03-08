from backend.database import add_vehicle, delete_vehicle, deactivate_vehicle
import sqlite3
import os

def show_logs():
    db_path = os.path.join('backend', 'smart_gate.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    print("\n--- 📜 ÚLTIMOS ACCESOS ---")
    cursor.execute("SELECT timestamp, name, plate FROM access_logs ORDER BY timestamp DESC LIMIT 20")
    for row in cursor.fetchall():
        print(f"[{row[0]}] {row[1]} - {row[2]}")
    conn.close()

def menu():
    while True:
        print("\n--- 🛡️ PANEL DE CONTROL SMART GATE ---")
        print("1. Ver quién ha entrado (Logs)")
        print("2. Añadir nuevo vehículo")
        print("3. Eliminar vehículo (Permanente)")
        print("4. Desactivar acceso (Temporal)")
        print("5. Salir")
        
        opcion = input("\nElige una opción: ")
        
        if opcion == "1":
            show_logs()
        elif opcion == "2":
            p = input("Matrícula: ")
            n = input("Nombre dueño: ")
            add_vehicle(p, n)
        elif opcion == "3":
            p = input("Matrícula a eliminar: ")
            delete_vehicle(p)
        elif opcion == "4":
            p = input("Matrícula a desactivar: ")
            deactivate_vehicle(p)
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()