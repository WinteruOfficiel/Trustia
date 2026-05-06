from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'expiration_date']
        # show expiration_date as a calendar
        widgets = {
            'expiration_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        base_input_class = (
            'mt-1 block w-full rounded-xl border border-slate-300 bg-white px-4 py-3 '
            'text-slate-900 shadow-sm transition placeholder:text-slate-400 '
            'focus:border-indigo-500 focus:outline-none focus:ring-4 focus:ring-indigo-100'
        )

        for field in self.fields.values():
            existing_classes = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'{existing_classes} {base_input_class}'.strip()

        self.fields['name'].widget.attrs['placeholder'] = 'Ex: Café arabica'
        self.fields['price'].widget.attrs['placeholder'] = 'Ex: 12.50'
        self.fields['expiration_date'].widget.attrs['class'] = (
            self.fields['expiration_date'].widget.attrs['class']
            + ' appearance-none'
        )