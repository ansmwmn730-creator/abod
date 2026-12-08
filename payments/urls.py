from django.urls import path

from .views import (
    payment_page,
    process_payment,
)


urlpatterns = [
    path(
        "<int:order_id>/",
        payment_page,
        name="payment_page"
    ),

    path(
        "process/<int:payment_id>/",
        process_payment,
        name="process_payment"
    ),
]