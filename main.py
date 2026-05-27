from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

app = Flask(__name__)

# Libera CORS TOTAL (inclusive preflight)
CORS(app, supports_credentials=True)

dados = {
    "martoth": {"hp": 89, "hpMax": 89, "mana": 139, "manaMax": 139, "shield": 20, "shieldMax": 20, "stamina": 68, "staminaMax": 68, "vit":50, "vitMax":50, "buff":0, "deBuff":0},
    "januario": {"hp": 77, "hpMax": 77, "mana": 119, "manaMax": 119, "shield": 10, "shieldMax": 10, "stamina": 77, "staminaMax": 77, "vit":50, "vitMax":50, "buff":0, "deBuff":0},
    "antares": {"hp": 105, "hpMax": 105, "mana": 45, "manaMax": 45, "shield": 15, "shieldMax": 15, "stamina": 113, "staminaMax": 113, "vit":50, "vitMax":50, "buff":0, "deBuff":0},
    "playerAlexandre": {"hp": 77, "hpMax": 77, "mana": 77, "manaMax": 77, "shield": 10, "shieldMax": 10, "stamina": 59, "staminaMax": 59, "vit":50, "vitMax":50, "buff":0, "deBuff":0},
    "hayden": {"hp": 77, "hpMax": 77, "mana": 83, "manaMax": 83, "shield": 5, "shieldMax": 5, "stamina": 120, "staminaMax": 120, "vit":50, "vitMax":50, "vari":0, "buff":0, "deBuff":0},
}

listaIniciativa = []
actionsTaken = 0
roundCont = 1


@app.route("/get_iniciativa")
def get_Iniciativa():
    return jsonify(listaIniciativa)

@app.route("/iniciativa.html")
def html_1():
    return send_from_directory(".", "iniciativa.html")

@app.route("/manipuladorHayden.html")
def html():
    return send_from_directory(".", "manipuladorHayden.html")

@app.route("/manipuladorMartoth.html")
def html5():
    return send_from_directory(".", "manipuladorMartoth.html")

@app.route("/manipuladorAntares.html")
def html6():
    return send_from_directory(".", "manipuladorAntares.html")

@app.route("/manipuladorJanuario.html")
def html7():
    return send_from_directory(".", "manipuladorJanuario.html")

@app.route("/manipuladorIniciativa.html")
def html8():
    return send_from_directory(".", "manipuladorIniciativa.html")

@app.route("/antaresSafe.html")
def html9():
    return send_from_directory(".", "antaresSafe.html")

@app.route("/haydenSafe.html")
def html91():
    return send_from_directory(".", "haydenSafe.html")

@app.route("/januarioSafe.html")
def html92():
    return send_from_directory(".", "januarioSafe.html")

@app.route("/martothSafe.html")
def html93():
    return send_from_directory(".", "martothSafe.html")

@app.route("/playerAlexandre.html")
def html94():
    return send_from_directory(".", "playerAlexandre.html")

@app.route("/playerAlexandreSafe.html")
def html95():
    return send_from_directory(".", "playerAlexandreSafe.html")

@app.route("/manipuladorPlayerAlexandre.html")
def html96():
    return send_from_directory(".", "manipuladorPlayerAlexandre.html")

@app.route("/hayden.html")
def html1():
    return send_from_directory(".", "hayden.html")

@app.route("/martoth.html")
def html2():
    return send_from_directory(".", "martoth.html")

@app.route("/januario.html")
def html3():
    return send_from_directory(".", "januario.html")

@app.route("/antares.html")
def html4():
    return send_from_directory(".", "antares.html")

@app.route("/data/<player>", methods=["GET", "OPTIONS"])
def get_data(player):
    if request.method == "OPTIONS":
        return '', 200
    return jsonify(dados.get(player, {}))

@app.route("/set/<player>/<chave>/<int:valor>", methods=["GET", "OPTIONS"])
def set_valor(player, chave, valor):
    if request.method == "OPTIONS":
        return '', 200

    if player in dados and chave in dados[player]:
        dados[player][chave] = valor
        return "OK"
    return "Erro"

@app.route("/init/prox", methods=["GET", "OPTIONS"])
def proximo_turno():
    global listaIniciativa, actionsTaken, roundCont
    if(len(listaIniciativa) > 0):
        primeiro = listaIniciativa[0]
        listaIniciativa.remove(listaIniciativa[0])
        listaIniciativa.append(primeiro)
        actionsTaken += 1
        if(actionsTaken >= len(listaIniciativa)):
            roundCont += 1
            actionsTaken = 0
    return "OK"

@app.route("/init/limpa", methods=["GET", "OPTIONS"])
def limpa():
    global listaIniciativa, roundCont, actionsTaken
    listaIniciativa = []
    roundCont = 0
    actionsTaken = 0
    return "OK"

@app.route("/init/remove/<nome>", methods=["GET", "OPTIONS"])
def retira(nome):
    global listaIniciativa, roundCont, actionsTaken
    exc = []

    listaIniciativa.sort(key=lambda x: x['name'])
    listaIniciativa.sort(key=lambda x: x['val'], reverse=True)
    for i in range(len(listaIniciativa)):
        if(listaIniciativa[i]["name"] == nome):
            exc = i
            break

    if(actionsTaken == exc and len(listaIniciativa)-1 == exc):
        actionsTaken = 0
        roundCont += 1

    if(actionsTaken > exc):
        actionsTaken -= 1

    listaIniciativa.remove(listaIniciativa[i])

    for i in range(actionsTaken):
        primeiro = listaIniciativa[0]
        listaIniciativa.remove(listaIniciativa[0])
        listaIniciativa.append(primeiro)
    return "OK"

@app.route("/init/round", methods=["GET", "OPTIONS"])
def passaRound():
    global roundCont
    return jsonify(roundCont)

@app.route("/init/add/<nome>/<path:color>/<int:valor>", methods=["GET", "OPTIONS"])
def adit_init(nome, color, valor):
    global listaIniciativa, actionsTaken
    if request.method == "OPTIONS":
        return '', 200

    # Se a cor vier com # (ex: #e74c3c), o 'path' ajuda a capturar, 
    # mas o ideal é garantir que ela seja uma string válida.
    nova_entrada = {
        "name": nome, 
        "val": valor, 
        "color": color if color.startswith('#') else f"#{color}"
    }

    listaIniciativa.append(nova_entrada)
    listaIniciativa.sort(key=lambda x: x['name'])
    listaIniciativa.sort(key=lambda x: x['val'], reverse=True)

    for i in range(actionsTaken):
        primeiro = listaIniciativa[0]
        listaIniciativa.remove(listaIniciativa[0])
        listaIniciativa.append(primeiro)

    return "OK"


app.run(host="0.0.0.0", port=5000)