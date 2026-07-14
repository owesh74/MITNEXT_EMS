from django import forms
from .models import Invoice, InvoiceLineItem


class InvoiceForm(forms.ModelForm):

    class Meta:

        model = Invoice

        fields = [
            "company",
            "client",
            "invoice_date",
            "discount",
            "status",
            "notes",
        ]

        widgets = {

            "company": forms.Select(attrs={"class": "form-select"}),

            "client": forms.Select(attrs={"class": "form-select"}),

            "invoice_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date"
                }
            ),

            "discount": forms.NumberInput(
                attrs={"class": "form-control"}
            ),

            "status": forms.Select(
                attrs={"class": "form-select"}
            ),

            "notes": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3
                }
            ),

        }


class InvoiceLineItemForm(forms.ModelForm):

    class Meta:

        model = InvoiceLineItem

        fields = [
            "service",
            "quantity",
        ]

        widgets = {

            "service": forms.Select(
                attrs={"class": "form-select"}
            ),

            "quantity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1
                }
            ),

        }