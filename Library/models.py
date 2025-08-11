from django.db import models

class Book(models.Model):
    title=models.CharField(max_length=100)
    Description=models.TextField()
    
class Laptop(models.Model):
    brand=models.CharField(max_length=200)
    model_name=models.CharField(max_length=200)
    user_type=models.CharField(max_length=200,null=True)
    
    
    
