from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import CatalogViewSet, MovieViewSet

router = DefaultRouter()
router.register(r"catalogs", CatalogViewSet, basename="catalog")
router.register(r"movies", MovieViewSet, basename="movie")

urlpatterns = [
    path("", include(router.urls)),
]



