from django.urls import path, reverse, reverse_lazy
from .views import SignUpView, demo_login
from django.contrib.auth import views as auth_views

urlpatterns = [
path("signup/", SignUpView.as_view(), name="signup"),

path(
    "password_reset/",
    auth_views.PasswordResetView.as_view(
        template_name="account/password_reset_form.html"
    ),
    name="password_reset"
),

path("password_reset_done/", auth_views.PasswordResetDoneView.as_view(template_name="account/password_reset_done.html"), name="password_reset_done"),

path(
    "password_reset_confirm/<uidb64>/<token>/",
    auth_views.PasswordResetConfirmView.as_view(
        template_name="account/password_reset_confirm.html",
        success_url=reverse_lazy("password_reset_complete")
    ),
    name="password_reset_confirm"
),

path(
    "password_reset_complete/",
    auth_views.PasswordResetCompleteView.as_view(
        template_name="account/password_reset_complete.html"
    ),
    name="password_reset_complete"
),
path("demo_login/", views.demo_login, name="demo_login")

]