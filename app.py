from flask import Flask, jsonify, request
from flask_pydantic_spec import FlaskPydanticSpec
from datetime import datetime

app = Flask(__name__)

spec = FlaskPydanticSpec('flask',
                         title='First API - SENAI',
                         version='1.0.0')
spec.register(app)


@app.route("/", methods=['GET'])
def principal():
    dados = {
        "msg": "Sua API está ONLINE"
    }
    return jsonify(dados), 200


@app.route("/cashback/<categoria>/<valor>", methods=['GET'])
def cashback(categoria, valor):
    try:
        categoria = categoria.upper()  # upper() para padronizar
        valor = float(valor)
        if categoria == "CELULAR":
            cashback = valor * 0.05
        elif categoria == "NOTEBOOK":
            cashback = valor * 0.08
        else:
            cashback = valor * 0.02

        if valor > 3000:
            cashback = cashback + 50

        data_hj = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        data_hj_iso = datetime.now().isoformat()

        dados = {
            "data_transacao": data_hj,
            "data_transacao_iso": data_hj_iso,
            "produto_catagoria": categoria,
            "valor_compra": valor,
            "cashback_final": cashback,

        }
        return jsonify(dados), 200
    except ValueError:
        dados = {
            "status": "error",
            "msg": "Dados invalidos"
        }
        return jsonify(dados), 400

    return {"msg": "teste"}


@app.route("/cashback", methods=['POST'])
def cashback_():
    """
    **API para calcular cashback**

    ##Endpoint
    GET/ cashback

    ## Parâmetros
    {
    "categoria": "CELULAR",
    "valor": 50.00,
    }

    ## Resposta(JSON)
    {
            "data_transacao": data_hj,
            "data_transacao_iso": data_hj_iso,
            "produto_catagoria": categoria,
            "valor_compra": valor,
            "cashback_final": cashback,

        }
    """
    try:
        dados_entrada = request.get_json()
        print(dados_entrada)
        categoria = dados_entrada["categoria"]
        valor = float(dados_entrada["valor"])
        if categoria == "CELULAR":
            cashback = valor * 0.05
        elif categoria == "NOTEBOOK":
            cashback = valor * 0.08
        else:
            cashback = valor * 0.02

        if valor > 3000:
            cashback = cashback + 50

        data_hj = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        data_hj_iso = datetime.now().isoformat()

        dados = {
            "data_transacao": data_hj,
            "data_transacao_iso": data_hj_iso,
            "produto_catagoria": categoria,
            "valor_compra": valor,
            "cashback_final": cashback,

        }
        return jsonify(dados), 200
    except ValueError:
        dados = {
            "status": "error",
            "msg": "Dados invalidos"
        }
        return jsonify(dados), 400

    return {"msg": "teste"}


if __name__ == '__main__':
    app.run(debug=True, port=5002, host='0.0.0.0')
