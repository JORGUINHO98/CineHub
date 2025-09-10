from rest_framework import serializers
from .models import Catalog, Movie


class CatalogSerializer(serializers.ModelSerializer):
    class Meta:
        model = Catalog
        fields = ["id", "name", "description"]


class MovieSerializer(serializers.ModelSerializer):
    catalog = CatalogSerializer(read_only=True)
    catalog_id = serializers.PrimaryKeyRelatedField(
        queryset=Catalog.objects.all(), source="catalog", write_only=True
    )

    class Meta:
        model = Movie
        fields = [
            "id",
            "title",
            "year",
            "genre",
            "status",
            "personal_note",
            "catalog",
            "catalog_id",
            "created_at",
            "updated_at",
        ]



