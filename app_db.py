import sqlite3
import hashlib
import datetime
from flask import Flask, jsonify


print("=========================================")
print(f"Fecha y Hora: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=========================================")

app = Flask(__name__)

def inicializar_base_datos():
    # Conexión a la base de datos SQLite local
    conn = sqlite3.connect('examen.db')
    c = conn.cursor()
    
   
    c.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            password_hash TEXT
        )
    ''')
    
    
    c.execute('DELETE FROM usuarios')
    
   
    integrantes = ["Carlos Barrera", "Integrante 2", "Integrante 3"]
    password_por_defecto = "Duoc2026"
    
   
    for integrante in integrantes:
        hash_asociado = hashlib.sha256(password_por_defecto.encode()).hexdigest()
        c.execute('INSERT INTO usuarios (nombre, password_hash) VALUES (?, ?)', (integrante, hash_asociado))
        
    conn.commit()
    conn.close()
    print("[+] Base de datos 'examen.db' creada e integrantes almacenados con hash exitosamente.")


@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    conn = sqlite3.connect('examen.db')
    c = conn.cursor()
    c.execute('SELECT nombre, password_hash FROM usuarios')
    filas = c.fetchall()
    conn.close()
    
   
    resultado = [{"usuario": u[0], "hash_sha256": u[1]} for u in filas]
    return jsonify(resultado)

if __name__ == '__main__':
    inicializar_base_datos()
    
    print("[+] Levantando servidor web local en el puerto 5800...")
    app.run(host='0.0.0.0', port=5800, debug=False)