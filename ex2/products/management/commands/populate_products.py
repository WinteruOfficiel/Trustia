"""Management command to populate the database with mock products."""

import random
from datetime import datetime, timedelta

from django.core.management.base import BaseCommand
from django.conf import settings

from products.models import Product


class Command(BaseCommand):
    help = "Populate the database with 10 random mock products (DEBUG mode only)"

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force population even if DEBUG is False',
        )

    def handle(self, *args, **options):
        if not settings.DEBUG and not options['force']:
            self.stdout.write(
                self.style.WARNING(
                    'This command only runs in DEBUG mode. Use --force to override.'
                )
            )
            return

        # Check if products already exist
        if Product.objects.exists():
            self.stdout.write(
                self.style.WARNING('Products already exist. Skipping population.')
            )
            return

        # Product name templates
        product_names = [
            'Pommes Bio',
            'Lait Frais',
            'Pain Complet',
            'Yaourt Nature',
            'Fromage Blanc',
            'Œufs Fermiers',
            'Miel Pur',
            'Beurre Doux',
            'Jus d\'Orange',
            'Chocolat Noir 70%',
        ]

        # Create 10 products
        products = []
        for i, name in enumerate(product_names[:10], 1):
            product = Product(
                name=name,
                price=round(random.uniform(2.00, 25.00), 2),
                expiration_date=datetime.now().date() + timedelta(days=random.randint(5, 90)),
            )
            products.append(product)

        Product.objects.bulk_create(products)

        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {len(products)} mock products.')
        )
