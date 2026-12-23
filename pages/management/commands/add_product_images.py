from django.core.management.base import BaseCommand
from cloudinary import uploader
from pages.models import Book


class Command(BaseCommand):
    help = "Upload demo product images to Cloudinary"

    products = {
        "Wireless Headphones": (
            "photo-1505740420928-5e560c06d30e"
        ),
        "Smart Watch": (
            "photo-1523275335684-37898b6baf30"
        ),
        "Laptop Backpack": (
            "photo-1553062407-98eeb64c6a62"
        ),
        "Bluetooth Speaker": (
            "photo-1608043152269-423dbba4e7e1"
        ),
        "Mechanical Keyboard": (
            "photo-1587829741301-dc798b83add3"
        ),
        "Wireless Mouse": (
            "photo-1527814050087-3793815479db"
        ),
        "Coffee Maker": (
            "photo-1495474472287-4d71bcdd2085"
        ),
        "Sports Water Bottle": (
            "photo-1602143407151-7111542de6e8"
        ),
        "Sunglasses": (
            "photo-1511499767150-a48a237f0083"
        ),
        "Desk Lamp": (
            "photo-1507473885765-e6ed057f782c"
        ),
    }

    def handle(self, *args, **options):

        for title, image_id in self.products.items():

            product = Book.objects.filter(
                title=title
            ).first()

            if not product:
                self.stdout.write(
                    self.style.WARNING(
                        f"Product not found: {title}"
                    )
                )
                continue

            try:
                image_url = (
                    f"https://images.unsplash.com/{image_id}"
                    "?auto=format&fit=crop&w=800&q=85"
                )

                result = uploader.upload(
                    image_url,
                    folder="abod/products",
                    public_id=image_id,
                    overwrite=True,
                    resource_type="image",
                )

                product.image = result["public_id"]
                product.save(update_fields=["image"])

                self.stdout.write(
                    self.style.SUCCESS(
                        f"Image uploaded: {title}"
                    )
                )

            except Exception as error:
                self.stdout.write(
                    self.style.ERROR(
                        f"Failed: {title} - {error}"
                    )
                )

        self.stdout.write(
            self.style.SUCCESS("Finished uploading images.")
        )