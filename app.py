from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

DB_PATH = 'clientes.db'

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Para acceder por nombre de columna
    return conn

def init_db():
    conn = get_db()
    conn.execute('''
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

# 1. LISTAR clientes (con búsqueda opcional)
@app.route('/')
def inicio():
    busqueda = request.args.get('q', '')
    conn = get_db()
    if busqueda:
        clientes = conn.execute('SELECT * FROM clientes WHERE nombre LIKE ?', ('%' + busqueda + '%',)).fetchall()
    else:
        clientes = conn.execute('SELECT * FROM clientes').fetchall()
    conn.close()
    return render_template('lista.html', clientes=clientes, busqueda=busqueda)

# 2. Mostrar FORMULARIO de registro
@app.route('/formulario')
def formulario():
    return render_template('registro.html')

# 3. GUARDAR nuevo cliente
@app.route('/guardar', methods=['POST'])
def guardar():
    nombre = request.form['nombre']
    email = request.form['email']
    telefono = request.form['telefono']
    
    conn = get_db()
    conn.execute('INSERT INTO clientes (nombre, email, telefono) VALUES (?, ?, ?)', (nombre, email, telefono))
    conn.commit()
    conn.close()
    
    return redirect(url_for('inicio'))

# 4. Mostrar FORMULARIO de EDITAR
@app.route('/editar/<int:id>')
def editar(id):
    conn = get_db()
    cliente = conn.execute('SELECT * FROM clientes WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('editar.html', cliente=cliente)

# 5. ACTUALIZAR cliente
@app.route('/actualizar/<int:id>', methods=['POST'])
def actualizar(id):
    nombre = request.form['nombre']
    email = request.form['email']
    telefono = request.form['telefono']
    
    conn = get_db()
    conn.execute('UPDATE clientes SET nombre=?, email=?, telefono=? WHERE id=?', (nombre, email, telefono, id))
    conn.commit()
    conn.close()
    
    return redirect(url_for('inicio'))

# 6. ELIMINAR cliente
@app.route('/eliminar/<int:id>')
def eliminar(id):
    conn = get_db()
    conn.execute('DELETE FROM clientes WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(debug=True)