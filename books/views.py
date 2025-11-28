from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import viewsets, permissions
from .models import Book
from .serializer import BookSerializer
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework import filters
from .permissions import IsOwnerOrReadOnly

# Create your views here.


class WelcomeAPIView(APIView):
    def get(self, request):
        return Response({"message": "Welcome to the Books API!"})


class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsOwnerOrReadOnly, IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'author']
    ordering_fields = ['published', 'title']
    
    def perfom_create(self, serializer):
        serializer.save(owner=self.request.user)
    