from django.db import models

from products.models import Product

class Invoice(models.Model):
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")

    def __str__(self):
        return f"Facture #{self.id} du {self.created_at.strftime('%d/%m/%Y')}"

    class Meta:
        ordering = ["-created_at"]

class InvoiceItem(models.Model):
    # Foreign key towards the parent Invoice, Cascade ensure that if we delete the invoice, the items are also deleted
    invoice = models.ForeignKey(Invoice, related_name='items', on_delete=models.CASCADE)
    
    # Foreign key towards the Product, Protect ensure we cannot delete a product that is already invoiced
    product = models.ForeignKey(Product, verbose_name="Produit", on_delete=models.PROTECT)
    
    quantity = models.PositiveIntegerField(default=1, verbose_name="Quantité")

    def __str__(self):
        return f"{self.quantity}x {self.product.name}"

    class Meta:
        ordering = ["product__name"]
