
from rest_framework import viewsets, status
from rest_framework.response import Response
from django.db.models import ProtectedError

from .models import Category
from .serializers import CategorySerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def destroy(self, request, *args, **kwargs):
        category = self.get_object()

        try:
            self.perform_destroy(category)
        except ProtectedError:
            return Response(
                {
                    "success": False,
                    "message": "Cannot delete category because it is referenced by products."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            {
                "success": True,
                "message": "Category deleted successfully."
            },
            status=status.HTTP_200_OK
        )
