from django.urls import path
from .views import list_book

urlpatterns = [
    path('list_b/',list_book)
]