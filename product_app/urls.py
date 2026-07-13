from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import CategoryViewSet, ProductViewSet, ProductImageViewSet

router = SimpleRouter()
router.register('category', CategoryViewSet),
router.register('product_image', ProductImageViewSet)
router.register('product', ProductViewSet)


urlpatterns = [
    path('', include(router.urls)),
]