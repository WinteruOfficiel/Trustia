from django import forms
from django.forms import inlineformset_factory
from .models import Invoice, InvoiceItem

# see: https://docs.djangoproject.com/en/6.0/topics/forms/modelforms/#inline-formsets
InvoiceItemFormSet = inlineformset_factory(
    Invoice, # parents 
    InvoiceItem, # child 
    fields=['product', 'quantity'], 
    extra=3, 
    can_delete=False 
)