from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('clientes.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT NOT NULL,
            telefono TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# Ruta principal: muestra la lista de clientes
@app.route('/')
def inicio():
    conn = sqlite3.connect('clientes.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM clientes')
    clientes = cursor.fetchall()
    conn.close()
    return render_template('lista.html', clientes=clientes)

# Ruta para mostrar el formulario de registro
@app.route('/formulario')
def formulario():
    return render_template('registro.html')

# Ruta para guardar los datos
@app.route('/guardar', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    email = request.form['email']
    telefono = request.form['telefono']
    
    conn = sqlite3.connect('clientes.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO clientes (nombre, email, telefono) VALUES (?, ?, ?)', (nombre, email, telefono))
    conn.commit()
    conn.close()
    
    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(debug=True)