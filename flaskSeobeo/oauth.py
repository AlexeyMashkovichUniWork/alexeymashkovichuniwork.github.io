from flaskSeobeo import app
from authlib.integrations.flask_client import OAuth
import os

oauth = OAuth(app)

oauth.register(
    name='yandex',
    client_id=os.environ.get("CLIENT_ID"),
    client_secret=os.environ.get("CLIENT_SECRET"),
    access_token_url='https://oauth.yandex.ru/token',
    access_token_params={'grant_type': 'authorization_code'},
    authorize_url='https://oauth.yandex.ru/authorize',
    authorize_params={'response_type': 'code', 'state': 'shitting my pants'},
    api_base_url='https://login.yandex.ru/',
    client_kwargs=None
)
