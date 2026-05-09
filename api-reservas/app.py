from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

reservas = []


@app.route('/reservas', methods=['POST'])
def criar_reserva():

    dados = request.json

    # Busca hóspedes da API hóspedes
    hospedes = requests.get(
        'http://api-hospedes:5000/hospedes'
    ).json()

    # Busca quartos da API quartos
    quartos = requests.get(
        'http://api-quartos:5001/quartos'
    ).json()

    hospede_existe = False
    quarto_existe = False

    # Verifica hóspede
    for h in hospedes:
        if h['id'] == dados['hospede_id']:
            hospede_existe = True

    # Verifica quarto
    for q in quartos:
        if q['numero'] == dados['quarto_numero']:
            quarto_existe = True

    # Validação
    if not hospede_existe:
        return jsonify({
            "erro": "Hóspede não encontrado"
        })

    if not quarto_existe:
        return jsonify({
            "erro": "Quarto não encontrado"
        })

    # Salva reserva
    reservas.append({
        "hospede_id": dados['hospede_id'],
        "quarto_numero": dados['quarto_numero']
    })

    return jsonify({
        "mensagem": "Reserva realizada com sucesso"
    })


@app.route('/reservas', methods=['GET'])
def listar_reservas():
    return jsonify(reservas)


@app.route('/health')
def health():
    return jsonify({
        "status": "API reservas online"
    })


app.run(
    host='0.0.0.0',
    port=5002
)