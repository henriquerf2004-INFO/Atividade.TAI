from flask import Flask, jsonify, request
from aluno import Aluno

app = Flask(__name__)


alunos = []

@app.route("/alunos", methods=["GET"])
def listar_alunos():
    return jsonify([aluno.to_dict() for aluno in alunos])


@app.route("/alunos", methods=["POST"])
def adicionar_aluno():
    dados = request.get_json()

    novo_aluno = Aluno(dados["nome"], dados["idade"])
    alunos.append(novo_aluno)

    return jsonify(novo_aluno.to_dict()), 201

if __name__ == "__main__":
    app.run(debug=True)