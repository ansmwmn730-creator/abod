from django import forms
from .models import Book


class BookForm(forms.ModelForm) :
	price = forms.DecimalField(required=True, widget=forms.NumberInput(attrs={'placeholder': '0.00'}))
	stock = forms.IntegerField(
    required=True,
    min_value=0,
    initial=None,
    widget=forms.NumberInput(attrs={
        'placeholder': 'Enter stock',
    })
)
	class Meta :
		model = Book
		fields = (
			"image",
			"title",
			"description",
			"stock",
			"price"
		)