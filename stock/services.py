
from django.db import transaction
from django.core.exceptions import ValidationError

from products.models import Product
from .models import StockMovement


@transaction.atomic
def create_stock_movement(product_id, movement_type, quantity):

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero!")

    product = Product.objects.select_for_update().get(id=product_id)

    if movement_type == StockMovement.STOCK_IN:
        product.quantity += quantity

    elif movement_type == StockMovement.STOCK_OUT:

        if product.quantity < quantity:
            raise ValidationError("Insufficient stock!")

        product.quantity -= quantity

    else:
        raise ValidationError("Invalid movement type!")

    product.save()

    movement = StockMovement.objects.create(
        product=product,
        movement_type=movement_type,
        quantity=quantity
    )

    return movement
