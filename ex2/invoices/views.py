from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, ListView, DetailView
from django.shortcuts import redirect
from decimal import Decimal

from django.db.models import Sum, F, DecimalField, ExpressionWrapper
from .models import Invoice
from .forms import InvoiceItemFormSet

class InvoiceListView(ListView):
    model = Invoice
    template_name = 'invoices/invoice_list.html'
    context_object_name = 'invoices'
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['items'] = InvoiceItemFormSet(prefix='items')
        return context

class InvoiceDetailView(DetailView):
    model = Invoice
    template_name = 'invoices/invoice_detail.html'
    context_object_name = 'invoice'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        total_items = self.object.items.aggregate(total=Sum('quantity'))['total'] or 0
        line_total = ExpressionWrapper(
            F('quantity') * F('product__price'),
            output_field=DecimalField(max_digits=12, decimal_places=2),
        )
        total_price = self.object.items.aggregate(total=Sum(line_total))['total'] or Decimal('0.00')
        total_price = total_price.quantize(Decimal('0.01'))
        
        context['total_items'] = total_items
        context['total_price'] = total_price
        return context

class InvoiceCreateView(CreateView):
    model = Invoice
    template_name = 'invoices/invoice_form.html'
    fields = [] 
    success_url = reverse_lazy('invoices:invoice-list')

    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        if self.request.POST:
            data['items'] = InvoiceItemFormSet(self.request.POST, prefix='items')
        else:
            data['items'] = InvoiceItemFormSet(prefix='items')
        return data

    def form_valid(self, form):
        context = self.get_context_data()
        items = context['items']
        
        if items.is_valid():
            self.object = form.save()
            items.instance = self.object
            items.save()
            return redirect(reverse('invoices:invoice-detail', args=[self.object.pk]))
        else:
            return self.render_to_response(self.get_context_data(form=form))
