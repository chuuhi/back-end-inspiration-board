from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from ..db import db


class Card(db.Model):
    card_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    message: Mapped[str]
    likes_count: Mapped[int]
    board_id: Mapped[int] = mapped_column(ForeignKey("board.board_id"))
    image_url: Mapped[str | None]

    def to_dict(self):
        return dict(
            card_id=self.card_id,
            message=self.message,
            likes_count=self.likes_count,
            board_id=self.board_id,
            image_url=self.image_url,
        )
