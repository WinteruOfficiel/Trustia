from django.core.management import call_command
from django.test import TestCase

from invoices.models import Invoice, InvoiceItem
from products.models import Product


class ProductModelTests(TestCase):
    def test_products_are_ordered_by_id(self):
        first = Product.objects.create(
            name="Zulu product",
            price="1.00",
            expiration_date="2030-01-01",
        )
        second = Product.objects.create(
            name="Alpha product",
            price="2.00",
            expiration_date="2030-01-02",
        )

        self.assertEqual(
            list(Product.objects.values_list("id", flat=True)),
            [first.id, second.id],
        )


class PopulateProductsCommandTests(TestCase):
    def test_command_cleans_and_seeds_demo_data(self):
        old_product = Product.objects.create(
            name="Old product",
            price="1.00",
            expiration_date="2030-01-01",
        )
        old_invoice = Invoice.objects.create()
        InvoiceItem.objects.create(invoice=old_invoice, product=old_product, quantity=1)

        call_command("populate_products", force=True, verbosity=0)

        self.assertFalse(Product.objects.filter(pk=old_product.pk).exists())
        self.assertEqual(Product.objects.count(), 30)
        self.assertEqual(Invoice.objects.count(), 5)
        self.assertEqual(InvoiceItem.objects.count(), 15)
