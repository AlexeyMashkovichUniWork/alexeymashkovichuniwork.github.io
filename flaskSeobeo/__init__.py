from flask import Flask

app = Flask(__name__)

from flaskSeobeo import database
from flaskSeobeo import login

from flaskSeobeo import routes