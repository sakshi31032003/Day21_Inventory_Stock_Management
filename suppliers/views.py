from rest_framework import viewsets, status
from rest_framework.response import Response
from django.db.models.deletion import ProtectedError

from .models import Supplier
from .serializers import SupplierSerializer


class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        try:
            self.perform_destroy(instance)

        except ProtectedError:
            return Response(
                {
                    "success": False,
                    "message": "Cannot delete supplier because it is associated with existing products.",
                    "errors": {
                        "detail": "This supplier is being used by products."
                    }
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(status=status.HTTP_204_NO_CONTENT)