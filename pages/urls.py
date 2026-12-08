from django.urls import path
from .views import HomePageView, book_create, AboutPageView, BookDetailView,  BookDeleteView

urlpatterns = [
	path("", HomePageView.as_view(), name="home"),
	
	path("image/", book_create, name="book_create"),
	
	path("about/", AboutPageView.as_view(), name="about"),
	
	path("book/<int:pk>/delete/", BookDeleteView.as_view(), name="book_delete"),
	
	path("book/<int:pk>/",  BookDetailView.as_view(), name="book_detail")
	
		
]