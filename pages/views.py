from django.shortcuts import render, redirect

# Create your views here.
from django.views.generic import TemplateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .forms import BookForm

from .models import Book

class HomePageView(TemplateView) :
	template_name = "home.html"
	
	def get_context_data(self, **kwargs) :
		context = super().get_context_data(**kwargs)
		context["books"]  = Book.objects.all()
		return context
		
		
class BookDetailView(DetailView):
    model = Book
    template_name = "book_detail.html"
    context_object_name = "book"

		
class AboutPageView(TemplateView) :
	template_name = "about.html"
	
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = BookForm()

    return render(request, "book_form.html", {"form": form})
		

class BookDeleteView(DeleteView) :
	model = Book
	template_name = "book_delete.html"
	success_url = reverse_lazy("home")
