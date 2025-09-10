from django.contrib import admin
from .models import Catalog, Movie


@admin.register(Catalog)
class CatalogAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "year", "genre", "status", "catalog")
    list_filter = ("genre", "status", "year", "catalog")
    search_fields = ("title", "genre", "status")



