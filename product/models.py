from django.db.models import Model, CharField, TextField, IntegerField, DateTimeField, ForeignKey, CASCADE
from django.contrib.auth.models import User

class Product(Model):
    title = CharField(max_length=64)
    text = TextField()
    price = IntegerField(default=0)
    owner = ForeignKey(User, on_delete=CASCADE)
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now_add=True)

