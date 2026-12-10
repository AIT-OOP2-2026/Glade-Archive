from peewee import Model, CharField, IntegerField
from .db import db

class Subject(Model):
    name = CharField(unique=True)
    credits = IntegerField()

    class Meta:
        database = db