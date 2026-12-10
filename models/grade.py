from peewee import Model, ForeignKeyField, CharField
from .db import db
from .user import User
from .subject import Subject

class Grade(Model):
    user = ForeignKeyField(User, backref='grades')
    subject = ForeignKeyField(Subject, backref='grades')
    rate = CharField()

    class Meta:
        database = db
