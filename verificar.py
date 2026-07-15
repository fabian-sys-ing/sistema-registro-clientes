import sqlite3

conn = sqlite3.connect('clientes.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM clientes')
clientes = cursor.fetchall()

print("=== CLIENTES REGISTRADOS ===")
for c in clientes:
    print(f"ID: {c[0]} | Nombre: {c[1]} | Email: {c[2]} | Tel: {c[3]}")

conn.close()