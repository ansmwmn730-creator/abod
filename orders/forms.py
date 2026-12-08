from django import forms
from .models import Order


class OrderForm(forms.ModelForm):

    class Meta:
        model = Order

        fields = [
            "full_name",
            "email",
            "phone",
            "address",
            "city",
            "country",
        ]

        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Full Name"
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Email Address"
            }),

            "phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Phone Number"
            }),

            "address": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Shipping Address"
            }),

            "city": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "City"
            }),

            "country": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Country"
            }),
        }