from flask import Blueprint, Response, request
from app.models.board import Board
from app.models.card import Card
from .image_utilities import upload_image_to_s3
from .route_utilities import validate_model
from ..db import db
import requests
import os

MAX_MESSAGE_LENGTH = 40

# No url_prefix: this file holds both /boards/<board_id>/cards and /cards/<card_id>
bp = Blueprint("cards_bp", __name__)


@bp.post("/boards/<board_id>/cards")
def create_card(board_id):
    board = validate_model(Board, board_id)

    request_body = request.get_json(silent=True) or {}
    message = str(request_body.get("message") or "").strip()

    if not message:
        return {"message": "Message is required"}, 400

    if len(message) > MAX_MESSAGE_LENGTH:
        return {"message": "Message must be 40 characters or fewer"}, 400

    new_card = Card(message=message, likes_count=0, board_id=board.board_id)
    db.session.add(new_card)
    db.session.commit()
    send_message_to_slack(board_id)

    return new_card.to_dict(), 201


@bp.get("/boards/<board_id>/cards")
def get_cards_for_board(board_id):
    board = validate_model(Board, board_id)

    query = (
        db.select(Card)
        .where(Card.board_id == board.board_id)
        .order_by(Card.card_id)
    )
    cards = db.session.scalars(query)

    return [card.to_dict() for card in cards], 200


@bp.delete("/cards/<card_id>")
def delete_card(card_id):
    card = validate_model(Card, card_id)

    db.session.delete(card)
    db.session.commit()

    return Response(status=204, mimetype="application/json")


@bp.put("/cards/<card_id>/like")
def like_card(card_id):
    card = validate_model(Card, card_id)

    card.likes_count += 1
    db.session.commit()

    return card.to_dict(), 200


@bp.post("/cards/<card_id>/image")
def upload_card_image(card_id):
    card = validate_model(Card, card_id)

    image = request.files.get("image")
    if not image or not image.mimetype.startswith("image/"):
        return {"messsage": "An image file is required"}, 400

    card.image_url = upload_image_to_s3(image, "cards")
    db.session.commit()

    return card.to_dict(), 200


def send_message_to_slack(board_id):
    board = validate_model(Board,board_id)

    slack_token = os.environ.get('SLACK_TOKEN')
    if not slack_token:
        print("SLACK_TOKEN environment variable is missing!")
        return
    url = os.environ.get('SLACK_API_URL')
    payload = {
        "text": (f"Someone just added a card to board: {board.title}"),
        "channel": "board-buddies"
    }
    headers = {
        "Authorization": f"Bearer {slack_token}"
    }
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        response.raise_for_status()
    
        response_data = response.json()
        if response_data.get("ok"):
            print("Message sent successfully!")
        else:
            print(f"Slack API Error: {response_data.get('error')}")

    except requests.exceptions.RequestException as e:
        print(f"HTTP Request failed: {e}")
            
    return Response(status=204, mimetype="application/json")