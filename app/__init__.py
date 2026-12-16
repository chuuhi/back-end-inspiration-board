from flask import Flask
from .db import db, migrate
from .routes.board_routes import board_bp
from .routes.card_routes import bp as cards_bp
from .models.board import Board
from .models.card import Card
import os
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv()

def create_app(config=None):
    app = Flask(__name__)
    CORS(app)
    app.config['CORS_HEADERS'] = 'Content-Type'

    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('SQLALCHEMY_DATABASE_URI')
    #SQLALCHEMY_TEST_DATABASE_URI for local testing
    #Connecting to delpoyed database through terminal
    #Once in the Postgres interactive terminal we can run \c RENDER_EXTERNAL_DATABASE_URL to connect to the database where RENDER_EXTERNAL_DATABASE_URL is the external database URL we copied from our Render database's dashboard earlier. We can list the database with \dt which should show us book, author, and alembic_version.
    #We can display the columns of the book table by running \d book which will show id, title, description, and author_id.
    #We can display the columns of the author table by running \d author which will show id and name.

    if config is not None:
        app.config.update(config)

    db.init_app(app)
    migrate.init_app(app, db)
    
    app.register_blueprint(board_bp)
    app.register_blueprint(cards_bp)

    return app