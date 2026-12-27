
from flask import Flask
from app.core.config import Config



def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)
    
    print('PyRate config Loding:', app.config['DEFAULT_RATE_LIMIT'])

    @app.route("/")
    def home():
        return {
            "success": True,
            "message": "PyRate API is running!"
        }

    return app
