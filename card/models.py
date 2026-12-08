from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from pages.models import Book

class Cart(models.Model):
    user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
on_delete=models.CASCADE,
related_name="carts"
)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart - {self.user}"

class CartItem(models.Model):
    cart = models.ForeignKey(
Cart,
on_delete=models.CASCADE,
related_name="items"
)

    book = models.ForeignKey(Book,
    on_delete=models.CASCADE
)

    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.book.title} - {self.quantity}"