from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from .models import Book


def book_list(request):
    books = Book.objects.filter(in_stock=True)

    category = request.GET.get("category", "")
    query = request.GET.get("q", "").strip()
    sort = request.GET.get("sort", "")

 
