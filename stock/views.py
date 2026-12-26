
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from .models import StockMovement
from .serializers import StockMovementSerializer
from .services import create_stock_movement


class StockMovementViewSet(viewsets.ModelViewSet):

    queryset = StockMovement.objects.all()
    serializer_class = StockMovementSerializer

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            movement = create_stock_movement(
                product_id=serializer.validated_data['product'].id,
                movement_type=serializer.validated_data['movement_type'],
                quantity=serializer.validated_data['quantity']
            )

        except Exception as error:
            raise ValidationError(str(error))

        output = self.get_serializer(movement)

        return Response(
            output.data,
            status=status.HTTP_201_CREATED
        )
