from decimal import Decimal
from datetime import date

from django.test import TestCase
from django.urls import reverse

from invoices.models import Invoice, InvoiceItem
from products.models import Product


class InvoiceDetailViewTests(TestCase):
    def test_invoice_totals_are_computed_correctly(self):
        product_one = Product.objects.create(
            name="Product one",
            price=Decimal("2.50"),
            expiration_date=date(2030, 1, 1),
        )
        product_two = Product.objects.create(
            name="Product two",
            price=Decimal("3.00"),
            expiration_date=date(2030, 1, 2),
        )

        invoice = Invoice.objects.create()
        InvoiceItem.objects.create(invoice=invoice, product=product_one, quantity=2)
        InvoiceItem.objects.create(invoice=invoice, product=product_two, quantity=3)

        response = self.client.get(reverse("invoices:invoice-detail", args=[invoice.pk]))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_items"], 5)
        self.assertEqual(response.context["total_price"], Decimal("14.00"))
