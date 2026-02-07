from django.db import models

# Create your models here.
class Categories(models.Model):
    category = models.CharField()
    category_added = models.DateTimeField(auto_now_add=True)

class News(models.Model):
    new_name = models.CharField()
    new_desc = models.TextField()
    new_category = models.ForeignKey(Categories, on_delete=models.CASCADE)
    new_added = models.DateTimeField(auto_now_add=True)