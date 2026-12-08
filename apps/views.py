from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from apps.models import CustomUser
from django.views.decorators.http import require_POST
# Create your views here.
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import CustomUserCreationForm

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    success_url = reverse_lazy("account_login")
    template_name = "account/signup.html"

    def form_valid(self, form):
        response = super().form_valid(form)

        self.request.session["signup_email"] = form.cleaned_data["email"]

        return response

@require_POST        
def demo_login(request):
    user = CustomUser.objects.get(username="demo_user")

    login(
        request,
        user,
        backend="django.contrib.auth.backends.ModelBackend"
    )
    messages.success(request, "You are logged in as a demo user.")

    return redirect("home")