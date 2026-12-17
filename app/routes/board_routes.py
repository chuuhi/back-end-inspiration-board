from flask import Blueprint , abort , make_response, request, Response
from app.models.board import Board
from ..db import db
from app.routes.route_utilities import validate_model

board_bp = Blueprint("board_bp", __name__, url_prefix="/boards")

@board_bp.get("")
def get_all_boards():
    query = db.select(Board) 

    boards = db.session.scalars(query)

    boards_response = []
    for board in boards:
        boards_response.append(board.to_dict())
            
    return boards_response, 200

@board_bp.post("")
def create_new_board():
    request_body = request.get_json()
    new_board = Board.from_dict(request_body)

    db.session.add(new_board)
    db.session.commit()
    return new_board.to_dict(), 201

@board_bp.put("/<board_id>")
def update_board(board_id):
    board = validate_model(Board,board_id)
    request_body = request.get_json()

    board.title = request_body["title"]
    board.owner = request_body["owner"]
    db.session.commit()

    return Response(status=204, mimetype="application/json")


@board_bp.delete("/<board_id>")
def delete_planet(board_id):
    board = validate_model(Board,board_id)
    db.session.delete(board)
    db.session.commit()

    return Response(status=204, mimetype="application/json")