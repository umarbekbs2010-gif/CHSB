from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from .models import Book


def book_list(request):
    books = Book.objects.filter(in_stock=True)

    category = request.GET.get("category", "")
    query = request.GET.get("q", "").strip()
    sort = request.GET.get("sort", "")

    if category:
        books = books.filter(category=category)

    if query:
        books = books.filter(Q(title__icontains=query) | Q(author__icontains=query))

    if sort == "cheap":
        books = books.order_by("price")
    elif sort == "expensive":
        books = books.order_by("-price")

    context = {
        "books": books,
        "categories": Book.Category.choices,
        "q": query,
        "selected_category": category,
        "sort": sort,
    }
    return render(request, "books/book_list.html", context)


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "books/book_detail.html", {"book": book})