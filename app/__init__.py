from flask import Flask
from app.routes import bp
from config import DevelopmentConfig, TestingConfig, ProductionConfig

config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def create_app(config_name="development"):
    app = Flask(__name__)
    config_class = config_map[config_name]
    app.config.from_object(config_class)

    app.register_blueprint(bp)

    return app