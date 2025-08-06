from flask import Flask
from flask_cors import CORS
from config import Config
from extensions import mysql  # import here

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    # Init MySQL
    mysql.init_app(app)

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.scan import scan_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(scan_bp, url_prefix="/scan")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
