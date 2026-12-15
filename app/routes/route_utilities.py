from flask import abort, make_response
from ..db import db


def validate_model(cls,board_id):
    try:
        board_id = int(board_id)
    except:
        response = {"message": f"{cls.__name__} {board_id} invalid"}
        abort(make_response(response , 400))

    query = db.select(cls).where(cls.id == board_id)
    board = db.session.scalar(query)
    
    if not board:
        response = {"message": f"{cls.__name__} {board_id} not found"}
        abort(make_response(response, 404))

    return board