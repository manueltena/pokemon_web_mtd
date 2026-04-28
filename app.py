from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# CONFIGURACIÓN DE CONEXIÓN
db_config = {
    'host': '192.168.1.167', 
    'user': 'manueltena_web',
    'password': '1234',
    'database': 'pokemon_db'
}

@app.route('/')
def index():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM Pokemons")
        pokemons = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('index.html', pokemons=pokemons)
    except Exception as e:
        return f"Error de conexión a la base de datos: {e}"

@app.route('/add', methods=['POST'])
def add():
    nombre = request.form['nombre']
    nivel = request.form['nivel']
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Pokemons (nombre, nivel) VALUES (%s, %s)", (nombre, nivel))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Pokemons WHERE id_pokemon = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    # Importante: host 0.0.0.0 para que ngrok pueda verlo
    app.run(host='0.0.0.0', port=5000, debug=True)

