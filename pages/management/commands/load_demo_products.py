from django.core.management.base import BaseCommand
from pages.models import Book


class Command(BaseCommand):
    help = "Load demo products into the store"

    def handle(self, *args, **options):

        products = [
            {
                "title": "Wireless Headphones",
                "description": "High-quality wireless headphones with clear sound and comfortable design. Category: Electronics.",
                "price": "25.00",
                "stock": 20,
            },
            {
                "title": "Smart Watch",
                "description": "Modern smartwatch with fitness tracking and smart notifications. Category: Electronics.",
                "price": "40.00",
                "stock": 15,
            },
            {
                "title": "Laptop Backpack",
                "description": "Durable backpack suitable for laptops and everyday use. Category: Fashion.",
                "price": "18.00",
                "stock": 25,
            },
            {
                "title": "Bluetooth Speaker",
                "description": "Portable Bluetooth speaker with powerful sound. Category: Electronics.",
                "price": "30.00",
                "stock": 12,
            },
            {
                "title": "Mechanical Keyboard",
                "description": "Professional mechanical keyboard for work and gaming. Category: Computer Accessories.",
                "price": "35.00",
                "stock": 10,
            },
            {
                "title": "Wireless Mouse",
                "description": "Ergonomic wireless mouse with accurate tracking. Category: Computer Accessories.",
                "price": "12.00",
                "stock": 30,
            },
            {
                "title": "Coffee Maker",
                "description": "Easy-to-use coffee maker for home and office. Category: Home and Kitchen.",
                "price": "45.00",
                "stock": 8,
            },
            {
                "title": "Sports Water Bottle",
                "description": "Reusable water bottle for sports and everyday activities. Category: Sports.",
                "price": "10.00",
                "stock": 20,
            },
            {
                "title": "Sunglasses",
                "description": "Stylish sunglasses for everyday outdoor use. Category: Fashion.",
                "price": "15.00",
                "stock": 18,
            },
            {
                "title": "Desk Lamp",
                "description": "Modern LED desk lamp suitable for studying and working. Category: Home and Office.",
                "price": "22.00",
                "stock": 14,
            },
        ]

        created_count = 0
        existing_count = 0

        for product in products:

            _, created = Book.objects.get_or_create(
                title=product["title"],
                defaults={
                    "description": product["description"],
                    "price": product["price"],
                    "stock": product["stock"],
                    "image": "",
                }
            )

            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(
                        f"Created: {product['title']}"
                    )
                )
            else:
                existing_count += 1
                self.stdout.write(
                    f"Already exists: {product['title']}"
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"\nFinished! Created: {created_count}, "
                f"Already existed: {existing_count}"
            )
        )