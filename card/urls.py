from django.urls import path
from .views import add_to_cart, view_cart, update_cart, remove_from_cart, update_cart_ajax


urlpatterns = [
    path("add/<int:book_id>/", add_to_cart, name="add_to_cart"),
    
    path("",  view_cart, name="view_cart"),
    
    path(
    "update/<int:item_id>/",
    update_cart,
    name="update_cart"
),

	path(
    "remove/<int:item_id>/",
    remove_from_cart,
    name="remove_from_cart"
),

path(
    "ajax/update/<int:item_id>/",
    update_cart_ajax,
    name="update_cart_ajax"
),

]