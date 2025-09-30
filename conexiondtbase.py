import sqlite3
import datetime
# Conecta a la base de datos

conn = sqlite3.connect('ptd.db')
cursor = conn.cursor()

# Crea tablas si no existen
cursor.execute('''
        CREATE TABLE IF NOT EXISTS Clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            correo_electronico TEXT,
            telefono TEXT
        )
    ''')
cursor.execute('''
        CREATE TABLE IF NOT EXISTS Productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            precio TEXT,
            año_vencimiento TEXT
        )
    ''')
conn.commit()
conn.close()


# Funciones CRUD para los productos
def agregar_producto(nombre, precio, añoVencida):
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Productos (nombre, precio, año_vencimiento) VALUES (?,?,?)", (nombre, precio, añoVencida))
    conn.commit()
    conn.close()

def ver_producto():
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Productos")
    productos = cursor.fetchall()
    for producto in productos:
        print(producto)
    conn.commit()
    conn.close()
   
def eliminar_producto(id_producto):
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Productos WHERE id=?", (id_producto,))
    conn.commit()
    conn.close()

def editar_producto(id_producto, nombre, precio, añoVencida):
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE Productos SET nombre=?, precio=?, año_vencimiento=? WHERE id=?", (nombre, precio, añoVencida, id_producto))
    conn.commit()
    conn.close()

# Funciones CRUD para clientes
def agregar_cliente(nombre, correo_electronico, telefono):
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Clientes (nombre, correo_electronico, telefono) VALUES (?,?,?)", (nombre, correo_electronico, telefono))
    conn.commit()
    conn.close()

def ver_clientes():
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Clientes")
    clientes = cursor.fetchall()
    for cliente in clientes:
        print(cliente)
    conn.commit()
    conn.close()

def eliminar_cliente(id_cliente):
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Clientes WHERE id=?", (id_cliente,))
    conn.commit()
    conn.close()

def editar_cliente(id_cliente, nombre, correo_electronico, telefono):
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("UPDATE Clientes SET nombre=?, correo_electronico=?, telefono=? WHERE id=?", (nombre, correo_electronico, telefono, id_cliente))
    conn.commit()
    conn.close()

#funcion para la factura
def validar_cliente(nombre):#primero hacemos una funcion para validar si el cliente esiste en la bbdd a traves de su nombre
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Clientes WHERE nombre = ?", (nombre,))
    resultado = cursor.fetchone()
    conn.commit()
    
#aqui devolveremos true si esiste o false si no esiste.
    if resultado:
        return True
    else:
        return False

#funcion de la ejecucion de la factura
def generate_Factura(idproducto):
    global cursor, conn
    conn = sqlite3.connect('ptd.db')
    cursor = conn.cursor()
    cursor.execute('SELECT nombre, precio, año_vencimiento FROM Productos WHERE id = ?', (idproducto,))
    tuplas = cursor.fetchone()#hacemos una variable llamada 'tupla' donde almacenaremos los datoc en forma de tuplas q nos da la bbdd
    if tuplas:#si hubo resultadoimprimimos los datos en formato factura
        current_date = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        invoice = f"RESULTADOS DE SU COMPRA...\n" \
                  f"\nsu producto: {tuplas[0]}\n" \
                  f"precio: {tuplas[1]}\n" \
                  f"Fecha de vencimiento: {tuplas[2]}\n" \
                  f"Fecha y hora de la factura: {current_date}\n" \
                  f"\nGrasias por su compra :)\n"
        print(invoice)
        conn.commit()
        conn.close()
    else:
        print("Producto no encontrada.")  