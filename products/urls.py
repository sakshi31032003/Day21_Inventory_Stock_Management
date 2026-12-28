from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='product-list'),

    path('<int:pk>/', views.ProductViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='product-detail'),
]