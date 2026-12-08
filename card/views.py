from django.shortcuts import get_object_or_404, redirect, render

# Create your views here.
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from pages.models import Book
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from decimal import Decimal
from .models import Cart, CartItem
from django.contrib import messages


@login_required
def add_to_cart(request, book_id):

    book = get_object_or_404(Book, id=book_id)

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        book=book
    )

    if book.stock <= 0:

        if created:
            cart_item.delete()

        messages.error(
            request,
            "Sorry, this product is out of stock."
        )

        return redirect("view_cart")

    if not created:

        if cart_item.quantity >= book.stock:

            messages.error(
                request,
                "Sorry, only the available stock can be purchased."
            )

            return redirect("view_cart")

        cart_item.quantity += 1
        cart_item.save()

    else:
        cart_item.quantity = 1
        cart_item.save()

    return redirect("view_cart")
    
@login_required
def view_cart(request):

    cart = Cart.objects.filter(
        user=request.user
    ).first()

    if cart:
        items = cart.items.select_related("book").all()
    else:
        items = []

    total = Decimal("0.00")

    for item in items:

        item.subtotal = (
            item.book.price * item.quantity
        )

        total += item.subtotal

    context = {
        "cart": cart,
        "items": items,
        "total": total,
    }

    return render(
        request,
        "card/card.html",
        context
    )
    
@login_required
def update_cart(request, item_id):

    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    action = request.POST.get("action")

    if action == "increase":
        item.quantity += 1
        item.save()

    elif action == "decrease":
        item.quantity -= 1

        if item.quantity <= 0:
            item.delete()
        else:
            item.save()

    return redirect("view_cart")


@login_required
def remove_from_cart(request, item_id):

    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    if request.method == "POST":
        item.delete()

    return redirect("view_cart")


@login_required
@require_POST
def update_cart_ajax(request, item_id):

    item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    action = request.POST.get("action")

    cart = item.cart

    if action == "increase":

        if item.quantity >= item.book.stock:
            return JsonResponse({
                "error": "Sorry, this product is out of stock."
            }, status=400)

        item.quantity += 1
        item.save()

    elif action == "decrease":

        item.quantity -= 1

        if item.quantity <= 0:
            item.delete()

            cart_items = cart.items.select_related("book")

            total = sum(
                (
                    cart_item.book.price * cart_item.quantity
                    for cart_item in cart_items
                ),
                Decimal("0.00")
            )

            return JsonResponse({
                "deleted": True,
                "total": str(total),
                "items_count": cart_items.count(),
            })

        item.save()

    else:
        return JsonResponse({
            "error": "Invalid action"
        }, status=400)

    cart_items = cart.items.select_related("book")

    total = sum(
        (
            cart_item.book.price * cart_item.quantity
            for cart_item in cart_items
        ),
        Decimal("0.00")
    )

    return JsonResponse({
        "deleted": False,
        "quantity": item.quantity,
        "subtotal": str(item.book.price * item.quantity),
        "total": str(total),
        "items_count": cart_items.count(),
    })