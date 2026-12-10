from peewee import SqliteDatabase
from .db import db
from .user import User
from .product import Product
from .order import Order
from .subject import Subject
from .grade import Grade

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
MODELS = [
    User,
    Product,
    Order,
    Subject,
    Grade,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    db.close()