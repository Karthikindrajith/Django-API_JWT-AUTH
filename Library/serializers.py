from rest_framework.serializers import ModelSerializer
from .models import Book,Laptop

class Book_serializer(ModelSerializer):
    class Meta:
        model = Book   
        fields = "__all__"  
        
        
class Laptop_serializer(ModelSerializer):
    class  Meta:
        model=Laptop
        fields="__all__"
