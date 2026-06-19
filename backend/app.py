from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from datetime import datetime
from flask_jwt_extended import (
    JWTManager, create_access_token,
    jwt_required, get_jwt_identity
)

SECRET = "beta_secret_key"

app = Flask(__name__)
CORS(app)

app.config["JWT_SECRET_KEY"] = SECRET
jwt = JWTManager(app)

# ================= DB =================
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="betagrafica"
    )

def normalizar_rol(role):
    return role.strip().lower() if role else "user"

# ================= REGISTER =================
@app.route('/api/register', methods=['POST'])
def register():
    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM usuarios WHERE email=%s", (data['email'],))
    if cursor.fetchone():
        return jsonify({"error": "Email ya existe"}), 400

    cursor.execute("""
        INSERT INTO usuarios (nombre, email, password, role)
        VALUES (%s,%s,%s,'user')
    """, (data['nombre'], data['email'], data['password']))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "OK"}), 201

# ================= LOGIN =================
@app.route('/api/login', methods=['POST'])
def login():
    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, nombre, email, role
        FROM usuarios
        WHERE email=%s AND password=%s
    """, (data['email'], data['password']))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if not user:
        return jsonify({"error": "Credenciales incorrectas"}), 401

    user["role"] = normalizar_rol(user["role"])

    token = create_access_token(identity=user)

    return jsonify({
        "token": token,
        "user": user
    })

# ================= PRODUCTS =================
@app.route('/api/productos', methods=['GET'])
def productos():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM productos")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

@app.route('/api/productos', methods=['POST'])
@jwt_required()
def crear_producto():
    user = get_jwt_identity()

    if user["role"] != "admin":
        return jsonify({"error": "No autorizado"}), 403

    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO productos (nombre, precio)
        VALUES (%s,%s)
    """, (data["nombre"], data["precio"]))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Producto creado"})

@app.route('/api/producto/<int:id>', methods=['PUT'])
@jwt_required()
def update_producto(id):
    user = get_jwt_identity()

    if user["role"] != "admin":
        return jsonify({"error": "No autorizado"}), 403

    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE productos
        SET nombre=%s, precio=%s
        WHERE id=%s
    """, (data["nombre"], data["precio"], id))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "OK"})

# ================= PEDIDOS =================
@app.route('/api/pedido', methods=['POST'])
@jwt_required()
def crear_pedido():
    user = get_jwt_identity()
    data = request.json

    fecha_entrega = datetime.strptime(data['fecha_entrega'], "%Y-%m-%d")
    dias = (fecha_entrega - datetime.now()).days

    prioridad = "baja"
    if dias <= 2:
        prioridad = "alta"
    elif dias <= 5:
        prioridad = "media"

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO pedidos
        (user_id, pedido, unidades, fecha_pedido, fecha_entrega, prioridad, estado)
        VALUES (%s,%s,%s,NOW(),%s,%s,'pendiente')
    """, (
        user["id"],
        data['pedido'],
        data['unidades'],
        data['fecha_entrega'],
        prioridad
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "OK"})

@app.route('/api/todos-pedidos', methods=['GET'])
@jwt_required()
def todos_pedidos():
    user = get_jwt_identity()

    if user["role"] != "admin":
        return jsonify({"error": "No autorizado"}), 403

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT p.*, u.nombre
        FROM pedidos p
        JOIN usuarios u ON u.id = p.user_id
        ORDER BY p.fecha_pedido DESC
    """)

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

@app.route('/api/pedido-estado/<int:id>', methods=['PUT'])
@jwt_required()
def update_estado(id):
    user = get_jwt_identity()

    if user["role"] != "admin":
        return jsonify({"error": "No autorizado"}), 403

    data = request.json

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE pedidos
        SET estado=%s
        WHERE id=%s
    """, (data["estado"], id))

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "OK"})

@app.route('/api/clientes')
@jwt_required()
def clientes():
    user = get_jwt_identity()

    if user["role"] != "admin":
        return jsonify({"error": "No autorizado"}), 403

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT id,nombre,email,role FROM usuarios")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)

if __name__ == "__main__":
    print("🚀 Backend listo en http://localhost:5000")
    app.run(debug=True, port=5000)