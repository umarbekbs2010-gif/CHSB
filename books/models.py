from django.db import models


class Book(models.Model):
    class Category(models.TextChoices):
        PROGRAMMING = 'programming', 'Dasturlash'
        BUSINESS = 'business', 'Biznes'
        PSYCHOLOGY = 'psychology', 'Psixologiya'
        FICTION = 'fiction', 'Badiiy'

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    category = models.CharField(
        max_length=50,
        choices=Category.choices,
        default=Category.PROGRAMMING,
    )
    price = models.DecimalField(max_digits=8, decimal_places=2)
    pages = models.PositiveIntegerField(default=100)
    in_stock = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_long_read(self):
        return self.pages > 350

    def __str__(self):
        return f"{self.title} — {self.author}"