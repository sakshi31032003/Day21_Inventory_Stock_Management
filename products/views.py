
from rest_framework import viewsets
from rest_framework import status
from rest_framework.filters import SearchFilter

from django.db.models.deletion import ProtectedError

from .models import Product
from .serializers import ProductSerializer
from config.responses import success_response, error_response


class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # Search by Product Name or SKU
    filter_backends = [SearchFilter]
    search_fields = ['name', 'sku']

    # GET - All Products
    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())

        serializer = self.get_serializer(queryset, many=True)

        return success_response(
            "Products retrieved successfully!",
            serializer.data
        )

    # GET - Single Product
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return success_response(
            "Product retrieved successfully!",
            serializer.data
        )

    # POST - Create Product
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        return success_response(
            "Product created successfully!",
            serializer.data,
            status.HTTP_201_CREATED
        )

    # PUT/PATCH - Update Product
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()

        serializer = self.get_serializer(
            instance,
            data=request.data,
            partial=partial
        )

        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)

        return success_response(
            "Product updated successfully!",
            serializer.data
        )

    # DELETE - Delete Product
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()

        try:
            self.perform_destroy(instance)

            return success_response(
                "Product deleted successfully!"
            )

        except ProtectedError:
            return error_response(
                "Product cannot be deleted because stock movements exist!",
                errors={
                    "product": [
                        "This product is linked to stock movement records."
                    ]
                },
                status_code=status.HTTP_409_CONFLICT
            )
