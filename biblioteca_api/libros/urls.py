from rest_framework.routers import DefaultRouter
from .views import LibrosViewSet, AutoresViewSet

router = DefaultRouter()
router.register(r'Libros', LibrosViewSet, basename='libros')
router.register(r'Autores', AutoresViewSet, basename='autores')

urlpatterns = router.urls