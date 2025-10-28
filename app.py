from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Crear base de datos y tablas si no existen
def init_database():
    conn = sqlite3.connect('viajes.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS paquetes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destino TEXT NOT NULL,
            precio REAL NOT NULL,
            duracion TEXT NOT NULL
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT NOT NULL,
            telefono TEXT
        )
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS reservas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            id_cliente INTEGER NOT NULL,
            id_paquete INTEGER NOT NULL,
            fecha_reserva DATE NOT NULL,
            FOREIGN KEY (id_cliente) REFERENCES clientes(id),
            FOREIGN KEY (id_paquete) REFERENCES paquetes(id)
        )
    ''')
    conn.commit()
    conn.close()

init_database()

# ------------------------------
# Página principal
# ------------------------------
@app.route('/')
def index():
    return render_template('index.html')

# ------------------------------
# CRUD DE PAQUETES
# ------------------------------
@app.route('/paquetes')
def paquetes_list():
    conn = sqlite3.connect('viajes.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM paquetes')
    paquetes = cursor.fetchall()
    conn.close()
    return render_template('paquetes.html', paquetes=paquetes)

@app.route('/paquetes/create')
def paquetes_create():
    return render_template('paquetes_create.html')

@app.route('/paquetes/save', methods=['POST'])
def paquetes_save():
    destino = request.form['destino']
    precio = request.form['precio']
    duracion = request.form['duracion']
    conn = sqlite3.connect('viajes.db')
    conn.execute('INSERT INTO paquetes (destino, precio, duracion) VALUES (?, ?, ?)', 
                 (destino, precio, duracion))
    conn.commit()
    conn.close()
    return redirect(url_for('paquetes_list'))

@app.route('/paquetes/edit/<int:id>')
def paquetes_edit(id):
    conn = sqlite3.connect('viajes.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM paquetes WHERE id = ?', (id,))
    paquete = cursor.fetchone()
    conn.close()
    return render_template('paquetes_edit.html', paquete=paquete)

@app.route('/paquetes/update', methods=['POST'])
def paquetes_update():
    id = request.form['id']
    destino = request.form['destino']
    precio = request.form['precio']
    duracion = request.form['duracion']
    conn = sqlite3.connect('viajes.db')
    conn.execute('UPDATE paquetes SET destino=?, precio=?, duracion=? WHERE id=?', 
                 (destino, precio, duracion, id))
    conn.commit()
    conn.close()
    return redirect(url_for('paquetes_list'))

@app.route('/paquetes/delete/<int:id>')
def paquetes_delete(id):
    conn = sqlite3.connect('viajes.db')
    conn.execute('DELETE FROM paquetes WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('paquetes_list'))

# ------------------------------
# CRUD DE CLIENTES
# ------------------------------
@app.route('/clientes')
def clientes_list():
    conn = sqlite3.connect('viajes.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM clientes')
    clientes = cursor.fetchall()
    conn.close()
    return render_template('clientes.html', clientes=clientes)

@app.route('/clientes/create')
def clientes_create():
    return render_template('clientes_create.html')

@app.route('/clientes/save', methods=['POST'])
def clientes_save():
    nombre = request.form['nombre']
    email = request.form['email']
    telefono = request.form['telefono']
    conn = sqlite3.connect('viajes.db')
    conn.execute('INSERT INTO clientes (nombre, email, telefono) VALUES (?, ?, ?)', 
                 (nombre, email, telefono))
    conn.commit()
    conn.close()
    return redirect(url_for('clientes_list'))

@app.route('/clientes/edit/<int:id>')
def clientes_edit(id):
    conn = sqlite3.connect('viajes.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM clientes WHERE id = ?', (id,))
    cliente = cursor.fetchone()
    conn.close()
    return render_template('clientes_edit.html', cliente=cliente)

@app.route('/clientes/update', methods=['POST'])
def clientes_update():
    id = request.form['id']
    nombre = request.form['nombre']
    email = request.form['email']
    telefono = request.form['telefono']
    conn = sqlite3.connect('viajes.db')
    conn.execute('UPDATE clientes SET nombre=?, email=?, telefono=? WHERE id=?', 
                 (nombre, email, telefono, id))
    conn.commit()
    conn.close()
    return redirect(url_for('clientes_list'))

@app.route('/clientes/delete/<int:id>')
def clientes_delete(id):
    conn = sqlite3.connect('viajes.db')
    conn.execute('DELETE FROM clientes WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('clientes_list'))

# ------------------------------
# RESERVAS
# ------------------------------
@app.route('/reservas')
def reservas_list():
    conn = sqlite3.connect('viajes.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT r.id, c.nombre AS cliente, p.destino AS destino, r.fecha_reserva
        FROM reservas r
        JOIN clientes c ON r.id_cliente = c.id
        JOIN paquetes p ON r.id_paquete = p.id
    ''')
    reservas = cursor.fetchall()

    cursor.execute('SELECT id, nombre FROM clientes')
    clientes = cursor.fetchall()

    cursor.execute('SELECT id, destino FROM paquetes')
    paquetes = cursor.fetchall()

    conn.close()
    return render_template('reservas.html', reservas=reservas, clientes=clientes, paquetes=paquetes)

@app.route('/reservas/save', methods=['POST'])
def reservas_save():
    id_cliente = request.form['id_cliente']
    id_paquete = request.form['id_paquete']
    fecha_reserva = request.form['fecha_reserva']
    conn = sqlite3.connect('viajes.db')
    conn.execute('INSERT INTO reservas (id_cliente, id_paquete, fecha_reserva) VALUES (?, ?, ?)', 
                 (id_cliente, id_paquete, fecha_reserva))
    conn.commit()
    conn.close()
    return redirect(url_for('reservas_list'))

@app.route('/reservas/delete/<int:id>')
def reservas_delete(id):
    conn = sqlite3.connect('viajes.db')
    conn.execute('DELETE FROM reservas WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('reservas_list'))

# ------------------------------
# VENTAS TOTALES
# ------------------------------
@app.route('/ventas')
def ventas_list():
    conn = sqlite3.connect('viajes.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT p.destino, SUM(p.precio) AS total_ventas, COUNT(r.id) AS total_reservas
        FROM reservas r
        JOIN paquetes p ON r.id_paquete = p.id
        GROUP BY p.destino
    ''')
    ventas = cursor.fetchall()
    conn.close()
    return render_template('ventas.html', ventas=ventas)


# ------------------------------
# GALERÍA DE DESTINOS
# ------------------------------
@app.route('/galeria')
def galeria():
    destinos = [
        {"nombre": "Isla del Sol", "imagen": "islaSol.jpg", "descripcion": "Ubicada en el Lago Titicaca, es un sitio sagrado de la cultura inca."},
        {"nombre": "Lago Titicaca", "imagen": "lagoT.jpg", "descripcion": "El lago navegable más alto del mundo, compartido entre Bolivia y Perú."},
        {"nombre": "Parque Sajama", "imagen": "parqueS.jpg", "descripcion": "Parque Nacional Sajama, hogar del nevado más alto de Bolivia."},
        {"nombre": "Salar de Uyuni", "imagen": "salar_uyuni.jpg", "descripcion": "El desierto de sal más grande del planeta, una maravilla natural."},
        {"nombre": "Tiwanaku", "imagen": "tiwanaku.jpg", "descripcion": "Centro arqueológico preincaico, patrimonio de la humanidad."}
    ]
    return render_template('galeria.html', destinos=destinos)



if __name__ == '__main__':
    app.run(debug=True, port=5001)
