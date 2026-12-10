from peewee import Model, CharField, IntegerField
from .db import db

class User(Model):
    nickname = CharField(max_length=8, unique=True)
    school_year = IntegerField()

    class Meta:
        database = db