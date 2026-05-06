from django import forms
from django.forms import inlineformset_factory
from .models import Invoice, InvoiceItem


class InvoiceItemForm(forms.ModelForm):
    class Meta:
        model = InvoiceItem
        fields = ['product', 'quantity']
        widgets = {
            'product': forms.Select(),
            'quantity': forms.NumberInput(attrs={'min': 1}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        base_class = (
            'mt-1 block w-full rounded-xl border border-slate-300 bg-white px-4 py-3 '
            'text-slate-900 shadow-sm transition focus:border-indigo-500 focus:outline-none focus:ring-4 focus:ring-indigo-100'
        )

        for field in self.fields.values():
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'{existing} {base_class}'.strip()

# see: https://docs.djangoproject.com/en/6.0/topics/forms/modelforms/#inline-formsets
InvoiceItemFormSet = inlineformset_factory(
    Invoice, # parents 
    InvoiceItem, # child 
    form=InvoiceItemForm,
    fields=['product', 'quantity'], 
    extra=1, 
    can_delete=True,
    min_num=1,
    validate_min=True
)