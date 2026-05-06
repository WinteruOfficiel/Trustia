from django.db import models

# Create your models here.
class Product(models.Model):
    # id is automatically created by Django
    # id = models.BigAutoField(auto_created=True, primary_key=True)

    name = models.CharField(max_length=200, verbose_name="Nom du produit")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Prix")
    expiration_date = models.DateField(verbose_name="Date de péremption")

    def __str__(self):
        return f"{self.name} ({self.price}€)"

    class Meta:
        # Ensure a deterministic ordering
        ordering = ["id"]