from flask import Blueprint , abort , make_response, request, Response
from app.models.board import Board
from ..db import db

board_bp = Blueprint("board_bp", __name__, url_prefix="/board")

@board_bp.get("")
def get_all_planets():
    query = db.select(Board)
    name = request.args.get("name")

    # if name:
    #     query = query.where(Planet.name == name)   

    boards = db.session.scalars(query)

    boards_response = []
    for board in boards:
        boards_response.append(board.to_dict())
            
    return boards_response, 200