from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb://mongo-db:27017/")

db = client.hotel

colecao = db.quartos

@app.route('/quartos', methods=['POST'])
def cadastrar_quarto():
    dados = request.json

    colecao.insert_one({
        "numero": dados['numero'],
        "tipo": dados['tipo'],
        "status": "disponivel"
    })

    return jsonify({"mensagem": "Quarto cadastrado"})

@app.route('/quartos', methods=['GET'])
def listar_quartos():
    quartos = []

    for q in colecao.find():
        quartos.append({
            "numero": q['numero'],
            "tipo": q['tipo'],
            "status": q['status']
        })

    return jsonify(quartos)

app.run(host='0.0.0.0', port=5001)