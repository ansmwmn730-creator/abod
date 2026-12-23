from django.shortcuts import render, redirect
from django.views.generic import TemplateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from .forms import BookForm
from .models import Book
from django.contrib import messages
from django.db.models import Q


class HomePageView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        query = self.request.GET.get("q", "").strip()

        books = Book.objects.all()

        if query:
            books = books.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query)
            )

        context["books"] = books
        context["search_query"] = query

        return context

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["books"] = Book.objects.all()
        return context


class BookDetailView(DetailView):
    model = Book
    template_name = "book_detail.html"
    context_object_name = "book"


class AboutPageView(TemplateView):
    template_name = "about.html"
@login_required
def book_create(request):

    messages.warning(
        request,
        "Product creation is currently unavailable. "
        "You can browse the store and explore its features, "
        "but adding new products is disabled."
    )

    return redirect("home")

class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    template_name = "book_delete.html"
    success_url = reverse_lazy("home")

    def get_queryset(self):
        if self.request.user.username == "demo_user":
            return Book.objects.none()

        if self.request.user.is_superuser:
            return Book.objects.all()

        return Book.objects.filter(owner=self.request.user)