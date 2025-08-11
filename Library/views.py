from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet
from rest_framework import generics
from .models import*
from .serializers import*

generics.CreateAPIView
generics.ListAPIView
generics.RetrieveAPIView
generics.DestroyAPIView
generics.UpdateAPIView

generics.ListCreateAPIView
generics.RetrieveDestroyAPIView
generics.RetrieveUpdateAPIView
generics.RetrieveUpdateDestroyAPIView


class BookView(ModelViewSet):
    queryset=Book.objects.all()
    serializer_class=Book_serializer
    
class LaptopView(generics.ListCreateAPIView):
    queryset=Laptop.objects.all()
    serializer_class=Laptop_serializer

class LaptopViewById(generics.RetrieveUpdateDestroyAPIView):
    queryset=Laptop.objects.all()
    serializer_class=Laptop_serializer
    