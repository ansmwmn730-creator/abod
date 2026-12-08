from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db import transaction
from decimal import Decimal

from .forms import OrderForm
from .models import Order, OrderItem
from card.models import Cart


@login_required
def checkout(request):

    cart = Cart.objects.filter(
        user=request.user
    ).first()

    if not cart or not cart.items.exists():
        return redirect("view_cart")

    items = cart.items.select_related("book").all()

    total = sum(
        (item.book.price * item.quantity for item in items),
        Decimal("0.00")
    )

    if request.method == "POST":

        form = OrderForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                order = form.save(commit=False)

                order.user = request.user
                order.total_price = total

                order.save()

                for item in items:

                    OrderItem.objects.create(
                        order=order,
                        book_title=item.book.title,
                        price=item.book.price,
                        quantity=item.quantity
                    )

                cart.items.all().delete()

            return redirect(
                "payment_page",
                order_id=order.id
            )

    else:
        form = OrderForm()

    context = {
        "form": form,
        "items": items,
        "total": total,
    }

    return render(
        request,
        "orders/checkout.html",
        context
    )


@login_required
def order_success(request, order_id):

    order = get_object_or_404(
        Order,
        id=order_id,
        user=request.user
    )

    return render(
        request,
        "orders/order_success.html",
        {"order": order}
    )


@login_required
def order_history(request):

    orders = Order.objects.filter(
        user=request.user
    ).prefetch_related(
        "items"
    ).order_by("-created_at")

    return render(
        request,
        "orders/order_history.html",
        {"orders": orders}
    )


@login_required
def order_detail(request, order_id):

    order = get_object_or_404(
        Order.objects.prefetch_related("items"),
        id=order_id,
        user=request.user
    )

    return render(
        request,
        "orders/order_detail.html",
        {"order": order}
    )