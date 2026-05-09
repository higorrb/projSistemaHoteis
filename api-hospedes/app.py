from flask import Flask, request, jsonify
import psycopg2
import time

app = Flask(__name__)

# Espera o postgres iniciar
time.sleep(10)

conn = psycopg2.connect(
    host="postgres-db",
    database="hotel",
    user="postgres",
    password="postgres"
)

cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS hospedes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    telefone VARCHAR(20)
)
''')

conn.commit()


@app.route('/hospedes', methods=['POST'])
def cadastrar_hospede():

    dados = request.json

    cur.execute(
        "INSERT INTO hospedes (nome, telefone) VALUES (%s, %s)",
        (dados['nome'], dados['telefone'])
    )

    conn.commit()

    return jsonify({
        "mensagem": "Hóspede cadastrado"
    })


@app.route('/hospedes', methods=['GET'])
def listar_hospedes():

    cur.execute("SELECT * FROM hospedes")

    hospedes = cur.fetchall()

    resultado = []

    for h in hospedes:
        resultado.append({
            "id": h[0],
            "nome": h[1],
            "telefone": h[2]
        })

    return jsonify(resultado)


@app.route('/health')
def health():
    return jsonify({
        "status": "API hóspedes online"
    })


app.run(
    host='0.0.0.0',
    port=5000
)