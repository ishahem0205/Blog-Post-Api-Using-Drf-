from rest_framework import serializers
from .models import *

class AuthorSerializers(serializers.ModelSerializer):
    class Meta:
        model=AuthorModel
        fields="__all__"

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=CategoryModel
        fields="__all__"


class PostSerializers(serializers.ModelSerializer):
    categorys=CategorySerializers( source="category", read_only=True)
    authors=AuthorSerializers( source="author", read_only=True)
    class Meta:
        model=PostModel
        fields=["title","content","category","published_date","author","categorys","authors"]


class CommentSerializers(serializers.ModelSerializer):
    posts=PostSerializers( source="post", read_only=True)
    class Meta:
        model=CommentModel
        fields=["post","author_name","content","posts"]
