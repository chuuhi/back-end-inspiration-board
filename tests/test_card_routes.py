from app.db import db
from app.models.card import Card


def test_create_card(client, one_board):
    response = client.post("/boards/1/cards", json={"message": "Keep going!"})

    assert response.status_code == 201
    assert response.get_json() == {
        "card_id": 1,
        "message": "Keep going!",
        "likes_count": 0,
        "board_id": 1,
    }

    card = db.session.get(Card, 1)
    assert card.message == "Keep going!"
    assert card.likes_count == 0
    assert card.board_id == 1


def test_create_card_blank_message(client, one_board):
    response = client.post("/boards/1/cards", json={"message": ""})

    assert response.status_code == 400
    assert response.get_json() == {"message": "Message is required"}
    assert db.session.scalars(db.select(Card)).all() == []


def test_create_card_message_41_characters(client, one_board):
    response = client.post("/boards/1/cards", json={"message": "a" * 41})

    assert response.status_code == 400
    assert response.get_json() == {
        "message": "Message must be 40 characters or fewer"
    }
    assert db.session.scalars(db.select(Card)).all() == []


def test_create_card_message_exactly_40_characters(client, one_board):
    message = "a" * 40

    response = client.post("/boards/1/cards", json={"message": message})

    assert response.status_code == 201
    assert response.get_json()["message"] == message


def test_create_card_board_not_found(client, one_board):
    response = client.post("/boards/999/cards", json={"message": "Keep going!"})

    assert response.status_code == 404
    assert response.get_json() == {"message": "Board 999 not found"}
    assert db.session.scalars(db.select(Card)).all() == []


def test_get_cards_for_board(client, one_card):
    response = client.get("/boards/1/cards")

    assert response.status_code == 200
    assert response.get_json() == [
        {
            "card_id": 1,
            "message": "You can do it!",
            "likes_count": 0,
            "board_id": 1,
        }
    ]


def test_delete_card(client, one_card):
    response = client.delete("/cards/1")

    assert response.status_code == 204
    assert db.session.get(Card, 1) is None
    assert client.get("/boards/1/cards").get_json() == []


def test_like_card(client, one_card):
    assert one_card.likes_count == 0

    response = client.put("/cards/1/like")

    assert response.status_code == 200
    assert response.get_json()["likes_count"] == 1
    assert db.session.get(Card, 1).likes_count == 1
