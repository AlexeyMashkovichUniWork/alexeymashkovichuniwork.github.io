from __future__ import annotations
from typing import List

from flaskSeobeo.database import db
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from flask_login import UserMixin

# Get model
class User(UserMixin, db.Model):
	id: Mapped[int] = mapped_column(primary_key=True)
	login: Mapped[str] = mapped_column(nullable=False)
	avatar: Mapped[str] = mapped_column()
	recordings: Mapped[List["Recording"]] = relationship(back_populates="user")

class Recording(db.Model):
	id: Mapped[int] = mapped_column(primary_key=True)
	user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
	user: Mapped["User"] = relationship(back_populates="recordings")
	name: Mapped[str] = mapped_column()
	start_time: Mapped[int] = mapped_column(nullable=False)
	end_time: Mapped[int] = mapped_column(nullable=True)
	events: Mapped[List["Event"]] = relationship(back_populates="recording")

class Event(db.Model):
	id: Mapped[int] = mapped_column(primary_key=True)
	recording_id: Mapped[int] = mapped_column(ForeignKey("recording.id"))
	recording: Mapped["Recording"] = relationship(back_populates="events")
	timestamp: Mapped[int] = mapped_column(nullable=False)
	event_type: Mapped[int] = mapped_column(nullable=False)
	event_data: Mapped[int] = mapped_column(nullable=False)