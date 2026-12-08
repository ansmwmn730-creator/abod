from django.shortcuts import render

# Create your views here.

from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from orders.models import Order
from .models import Payment


@login_required
def payment_page(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    payment, created = Payment.objects.get_or_create(
        order=order,
        defaults={
            "user": request.user,
            "amount": order.total_price,
        }
    )

    return render(
        request,
        "payments/payment.html",
        {
            "order": order,
            "payment": payment,
        }
    )


@login_required
@require_POST
def process_payment(request, payment_id):

    payment = get_object_or_404(
        Payment,
        id=payment_id,
        user=request.user
    )

    if payment.status != "pending":
        return redirect(
            "payment_page",
            order_id=payment.order.id
        )

    result = request.POST.get("result")
    order = payment.order

    if result == "success":

        payment.status = "succeeded"
        payment.save(update_fields=["status"])

        order.status = "processing"
        order.save(update_fields=["status"])

        return render(
            request,
            "payments/payment_success.html",
            {
                "order": order,
                "payment": payment,
            }
        )

    elif result == "failed":

        payment.status = "failed"
        payment.save(update_fields=["status"])

        return render(
            request,
            "payments/payment_failed.html",
            {
                "order": order,
                "payment": payment,
            }
        )

    return redirect(
        "payment_page",
        order_id=order.id
    )