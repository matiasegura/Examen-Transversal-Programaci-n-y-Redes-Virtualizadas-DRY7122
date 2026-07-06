from flask import Flask, request
import hashlib
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("usuarios.db")
    c = conn.cursor()
    # Corrección de sintaxis: Usamos NOT NULL UNIQUE para estructurar la tabla correctamente
    c.execute("""CREATE TABLE IF NOT EXISTS usuarios
                 (nombre TEXT PRIMARY KEY, password_hash TEXT NOT NULL UNIQUE)""")
    conn.commit()
    conn.close()

def agregar_usuario(nombre, password):
    hash_pass = hashlib.sha256(password.encode()).hexdigest()
    conn = sqlite3.connect("usuarios.db")
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO usuarios VALUES (?, ?)", (nombre, hash_pass))
    conn.commit()
    conn.close()

def validar_usuario(nombre, password):
    if not nombre or not password:
        return False
    hash_pass = hashlib.sha256(password.encode()).hexdigest()
    conn = sqlite3.connect("usuarios.db")
    c = conn.cursor()
    c.execute("SELECT password_hash FROM usuarios WHERE nombre=?", (nombre,))
    row = c.fetchone()
    conn.close()
    return row is not None and row[0] == hash_pass

@app.route("/")
def home():
    return "<h1>Sistema de gestión de usuarios - DRY7122</h1>"

@app.route("/login", methods=["GET"])
def login():
    nombre = request.args.get("usuario")
    password = request.args.get("password")
    if validar_usuario(nombre, password):
        return f"Usuario {nombre} autenticado correctamente."
    return "Credenciales inválidas."

if __name__ == "__main__":
    init_db()
    # Carga inicial automática de los integrantes del grupo
    agregar_usuario("Esteban Molina", "duoc2026")
    agregar_usuario("Matias Segura", "redes2026")
    
    print("[+] Servidor levantado con éxito. Escuchando en el puerto 5800...")
    app.run(host="0.0.0.0", port=5800)
