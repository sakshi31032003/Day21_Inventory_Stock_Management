from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from rest_framework.routers import DefaultRouter

from products.views import ProductViewSet
from categories.views import CategoryViewSet
from suppliers.views import SupplierViewSet
from stock.views import StockMovementViewSet


def health_check(request):
    return JsonResponse({
        "status": "success",
        "message": "Inventory & Stock Management API is running",
        "project": "Inventory & Stock Management REST API"
    })


router = DefaultRouter()

router.register('products', ProductViewSet)
router.register('categories', CategoryViewSet)
router.register('suppliers', SupplierViewSet)
router.register('stock-movements', StockMovementViewSet)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/health/', health_check, name='health-check'),
    path('api/', include(router.urls)),
]