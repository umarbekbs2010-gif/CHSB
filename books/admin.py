from django.contrib import admin
from .models import Book    

# Register your models here.


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "price", "pages", "in_stock")
    list_filter = ("category", "in_stock")
    search_fields = ("title", "author")
    list_editable = ("price", "in_stock")
