from flask import Blueprint, request, jsonify
from src.service.figurinha_service import FiguerinhaService
from src.domain.exceptions import DomainException


class FiguerinhaHandler:
    def __init__(self, service: FiguerinhaService):
        self.service = service
        self.blueprint = Blueprint("figurinhas", __name__)
        self._registrar_rotas()

    def _registrar_rotas(self):
        self.blueprint.route("/figurinha", methods=["POST"])(self.criar_figurinha)
        self.blueprint.route("/figurinha", methods=["GET"])(self.listar_figurinhas)
        self.blueprint.route("/figurinha/<int:id>", methods=["GET"])(
            self.obter_figurinha
        )
        self.blueprint.route("/figurinha/<int:id>", methods=["PUT"])(
            self.atualizar_figurinha
        )
        self.blueprint.route("/figurinha/<int:id>", methods=["DELETE"])(
            self.deletar_figurinha
        )

    def criar_figurinha(self):
        try:
            dados = request.get_json()

            if not dados:
                return jsonify({"error": "Corpo da requisição vazio"}), 400

            figurinha = self.service.criar_figurinha(
                numero=dados.get("numero"),
                tipo=dados.get("tipo"),
                posicao=dados.get("posicao"),
            )

            return jsonify(figurinha.to_dict()), 201

        except DomainException as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": "Erro interno do servidor"}), 500

    def listar_figurinhas(self):
        try:
            tipo = request.args.get("tipo")
            posicao = request.args.get("posicao")

            figurinhas = self.service.listar_figurinhas(tipo=tipo, posicao=posicao)

            return jsonify([f.to_dict() for f in figurinhas]), 200

        except DomainException as e:
            return jsonify({"error": str(e)}), 400
        except Exception as e:
            return jsonify({"error": "Erro interno do servidor"}), 500

    def obter_figurinha(self, id: int):
        try:
            figurinha = self.service.obter_figurinha(id)
            return jsonify(figurinha.to_dict()), 200

        except DomainException as e:
            return jsonify({"error": str(e)}), 404
        except Exception as e:
            return jsonify({"error": "Erro interno do servidor"}), 500

    def atualizar_figurinha(self, id: int):
        try:
            dados = request.get_json()

            if not dados:
                return jsonify({"error": "Corpo da requisição vazio"}), 400

            figurinha = self.service.atualizar_figurinha(
                id=id,
                numero=dados.get("numero"),
                tipo=dados.get("tipo"),
                posicao=dados.get("posicao"),
            )

            return jsonify(figurinha.to_dict()), 200

        except DomainException as e:
            status = 404 if "não encontrado" in str(e) else 400
            return jsonify({"error": str(e)}), status
        except Exception as e:
            return jsonify({"error": "Erro interno do servidor"}), 500

    def deletar_figurinha(self, id: int):
        try:
            self.service.deletar_figurinha(id)
            return "", 204

        except DomainException as e:
            return jsonify({"error": str(e)}), 404
        except Exception as e:
            return jsonify({"error": "Erro interno do servidor"}), 500
