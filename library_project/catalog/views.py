from django.shortcuts import render
from rest_framework import viewsets,status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Book
from .serializers import BookSerializer
# Create your views here.

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all().order_by('created_at')
    serializer_class = BookSerializer

    @action(detail=True, methods=['post'])
    def borrow(self, request, pk=None):
        book = self.get_object()
        if book.quantity <= 0:
            return Response({'detail':'Not available'}, status=status.HTTP_400_BAD_REQUEST)
        book.quantity -= 1
        book.save()
        return Response({'status':'borrowed', 'remaining': book.quantity})

    @action(detail=True, methods=['post'])
    def return_book(self, request, pk=None):
        book = self.get_object()
        book.quantity += 1
        book.save()
        return Response({'status':'returned', 'quantity': book.quantity})