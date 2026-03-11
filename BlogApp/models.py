from django.db import models

# Create your models here.

class AuthorModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    email=models.EmailField(max_length=100, null=True)

    def __str__(self):
        return self.name

class CategoryModel(models.Model):
    name=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True)

    def __str__(self):
        return self.name
    
class PostModel(models.Model):
    title=models.CharField(max_length=100, null=True)
    content=models.TextField(max_length=100, null=True)
    category=models.ForeignKey(CategoryModel, on_delete=models.CASCADE, null=True)
    published_date=models.DateField(auto_now_add=True) 
    author=models.ForeignKey(AuthorModel, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return f"{self.title}-{self.category.name}"

class CommentModel(models.Model):
    post=models.ForeignKey(PostModel, on_delete=models.CASCADE, null=True)
    author_name=models.CharField(max_length=100, null=True)
    content=models.TextField(null=True)
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.post.title}-{self.author_name}"