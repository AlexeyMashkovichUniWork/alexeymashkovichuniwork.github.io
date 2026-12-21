from flaskSeobeo import app
from flaskSeobeo.database import db
from flaskSeobeo.model import User
from sqlalchemy import select
from flask_login import LoginManager, login_user, logout_user, current_user

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, user_id)

def user_create(profile):
    user = User(
        id=int(profile["id"]),
        login=profile["login"],
        avatar=None if profile["is_avatar_empty"] else profile["default_avatar_id"],
    )
    db.session.add(user)
    db.session.commit()

    return user.id

def user_delete(id):
	db.session.delete(id)
	db.session.commit()

def user_authorize(profile):
	user_id = int(profile['id'])
	if not (db.session.execute(select(User).where(User.id == user_id)).first()):
		user_create(profile)
	login_user(load_user(user_id))

def user_logout():
	logout_user()

def user_get_avatar_url():
	user = (db.session.get(User, current_user.id))
	urlfun = lambda x, y : f"https://avatars.yandex.net/get-yapic/{x}/{y}"
	return urlfun(user.avatar, 'islands-50')

