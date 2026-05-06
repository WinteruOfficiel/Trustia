"""Reset the demo data and seed mock products plus mock invoices."""

from decimal import Decimal
from datetime import date, timedelta

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils import timezone

from invoices.models import Invoice, InvoiceItem
from products.models import Product


PRODUCT_NAMES = [
    "Farine T55",
    "Lait entier",
    "Pain complet",
    "Yaourt nature",
    "Fromage blanc",
    "Œufs fermiers",
    "Riz basmati",
    "Pâtes complètes",
    "Tomates cerises",
    "Pommes Gala",
    "Bananes",
    "Huile d'olive",
    "Beurre doux",
    "Sucre roux",
    "Café moulu",
    "Thé vert",
    "Jus d'orange",
    "Chocolat noir",
    "Miel de fleurs",
    "Biscuits au beurre",
    "Confiture de fraise",
    "Compote de pomme",
    "Eau pétillante",
    "Salade romaine",
    "Poulet rôti",
    "Saumon frais",
    "Lentilles vertes",
    "Pois chiches",
    "Quinoa",
    "Graines de chia",
]


class Command(BaseCommand):
    help = "Reset demo data and seed 30 products with 5 invoices (DEBUG mode only)"

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            action="store_true",
            help="Force execution even if DEBUG is False",
        )

    def handle(self, *args, **options):
        if not settings.DEBUG and not options["force"]:
            self.stdout.write(
                self.style.WARNING(
                    "This command only runs in DEBUG mode. Use --force to override."
                )
            )
            return

        self._clear_demo_data()
        products = self._create_products()
        invoices = self._create_invoices(products)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed completed: {len(products)} products, {len(invoices)} invoices, "
                f"{InvoiceItem.objects.count()} invoice items."
            )
        )

    def _clear_demo_data(self):
        InvoiceItem.objects.all().delete()
        Invoice.objects.all().delete()
        Product.objects.all().delete()

    def _create_products(self):
        products = []
        today = date.today()

        for index, name in enumerate(PRODUCT_NAMES, start=1):
            product = Product.objects.create(
                name=name,
                price=(Decimal("1.75") + Decimal(index) * Decimal("0.85")).quantize(Decimal("0.01")),
                expiration_date=today + timedelta(days=14 + index),
            )
            products.append(product)

        return products

    def _create_invoices(self, products):
        invoices = []
        chunk_size = 3

        for invoice_index in range(5):
            invoice = Invoice.objects.create()
            Invoice.objects.filter(pk=invoice.pk).update(
                created_at=timezone.now() - timedelta(days=invoice_index)
            )
            invoice.refresh_from_db()
            invoices.append(invoice)

            start = invoice_index * chunk_size
            end = start + chunk_size
            invoice_products = products[start:end]

            for line_index, product in enumerate(invoice_products, start=1):
                InvoiceItem.objects.create(
                    invoice=invoice,
                    product=product,
                    quantity=invoice_index + line_index,
                )

        return invoices
