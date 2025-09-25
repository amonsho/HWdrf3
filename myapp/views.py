from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Book
from .serializers import BookSerializer
from .filters import books_filters
from .pagination import BookPagination



@api_view(['GET'])
def list_book(request):
    books = Book.objects.all()
    books = books_filters(books,request.GET)

    paginator = BookPagination()
    paginated_books = paginator.paginate_queryset(books,request)

    serializer = BookSerializer(paginated_books, many=True)
    return paginator.get_paginated_response(serializer.data)
