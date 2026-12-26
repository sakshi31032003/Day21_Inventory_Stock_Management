from rest_framework import serializers
from .models import StockMovement


class StockMovementSerializer(serializers.ModelSerializer):

    class Meta:
        model = StockMovement
        fields = '__all__'

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be greater than zero!"
            )
        return value

    def validate_movement_type(self, value):
        if value not in ['STOCK_IN', 'STOCK_OUT']:
            raise serializers.ValidationError(
                "Invalid movement type!"
            )
        return value