from peewee import Model, ForeignKeyField, CharField
from .db import db
from .user import User
from .product import Product

class Grade(Model):
    user = ForeignKeyField(User, backref='grades')
    subject = ForeignKeyField(Product, backref='grades')
    rate = CharField()

    class Meta:
        database = db
