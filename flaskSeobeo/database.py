from flaskSeobeo import app
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
import os

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get("DB_SECRET_KEY")


class Base(DeclarativeBase):
	pass

db = SQLAlchemy(model_class=Base)
db.init_app(app)

from flaskSeobeo import model

# Create database
with app.app_context():
    db.create_all()
