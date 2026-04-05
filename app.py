import re
from flask import Flask, jsonify

import requests

app = Flask(__name__)


def is_valid_cep(cep: str) -> bool:
    return bool(re.match(r"^\d{8}$", cep))


@app.route("/cep/<cep>", methods=["GET"])
def get_cep(cep):
    if not is_valid_cep(cep):
        return jsonify({"error": "CEP inválido. Informe 8 dígitos numéricos."}), 400

    try:
        response = requests.get(
            f"https://viacep.com.br/ws/{cep}/json/", timeout=10
        )
        data = response.json()

        if "erro" in data:
            return jsonify({"error": "CEP não encontrado"}), 404

        return jsonify(data)
    except requests.RequestException:
        return jsonify({"error": "Falha ao consultar o serviço ViaCEP"}), 502


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
