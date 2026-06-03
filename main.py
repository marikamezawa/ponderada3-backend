from flask import Flask
from src.repository.figurinha_repository import FiguerinhaRepositorySQLite
from src.service.figurinha_service import FiguerinhaService
from src.handler.figurinha_handler import FiguerinhaHandler


def criar_app():
    """Cria e configura a aplicação Flask com injeção de dependência"""
    app = Flask(__name__)

    # Injeção de dependência: criamos as camadas de dentro para fora
    repository = FiguerinhaRepositorySQLite()
    service = FiguerinhaService(repository)
    handler = FiguerinhaHandler(service)

    # Registrar o blueprint de rotas
    app.register_blueprint(handler.blueprint)

    return app


if __name__ == "__main__":
    app = criar_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
