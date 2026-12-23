from django.db import models
from django.core.validators import MinValueValidator


class Product(models.Model):

    class StatusChoices(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        OUT_OF_STOCK = 'OUT_OF_STOCK', 'Out of Stock'
        DISCONTINUED = 'DISCONTINUED', 'Discontinued'

    category = models.ForeignKey(
        'categories.Category',
        on_delete=models.PROTECT,
        related_name='products',
        null=True,
        blank=True
    )

    supplier = models.ForeignKey(
        'suppliers.Supplier',
        on_delete=models.PROTECT,
        related_name='products',
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)

    sku = models.CharField(
        max_length=50,
        unique=True
    )

    description = models.TextField(blank=True)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    quantity = models.PositiveIntegerField(default=0)

    status = models.CharField(
        max_length=20,
        choices=StatusChoices.choices,
        default=StatusChoices.AVAILABLE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name