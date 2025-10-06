from flask import Flask

app = Flask(__name__)

# ルート登録（必須）
from . import main
