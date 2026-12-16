from flask import abort, make_response
from ..db import db


def validate_model(cls,board_id):
    try:
        board_id = int(board_id)
    except:
        response = {"message": f"{cls.__name__} {board_id} invalid"}
        abort(make_response(response , 400))

    #query = db.select(cls).where(cls.id == board_id)
    #board = db.session.scalar(query)
    board = db.session.get(cls, board_id)
    '''
    cls.id looked for a column named id, but our models' primary keys
    are named board_id and card_id, so it would crash. db.session.get(cls, board_id)
    finds the row by its primary key, whatever the column is called, so it
    works for both Board and Card.'''

    if not board:
        response = {"message": f"{cls.__name__} {board_id} not found"}
        abort(make_response(response, 404))

    return board
