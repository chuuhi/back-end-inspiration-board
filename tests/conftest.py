import os

import pytest
from dotenv import load_dotenv
from flask.signals import request_finished

from app import create_app
from app.db import db
from app.models.board import Board
from app.models.card import Card

load_dotenv()


@pytest.fixture
def app():
    test_config = {
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": os.environ["SQLALCHEMY_TEST_DATABASE_URI"],
    }
    app = create_app(test_config)

    # Clear the session after each request so tests read fresh data from the database
    @request_finished.connect_via(app)
    def expire_session(sender, response, **extra):
        db.session.remove()

    with app.app_context():
        db.create_all()
        yield app

        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def one_board(app):
    board = Board(title="Reminders", owner="Ada")
    db.session.add(board)
    db.session.commit()
    return board


@pytest.fixture
def one_card(one_board):
    card = Card(message="You can do it!", likes_count=0, board_id=one_board.board_id)
    db.session.add(card)
    db.session.commit()
    return card
