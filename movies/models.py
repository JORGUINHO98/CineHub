from django.db import models


class Catalog(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.name


class Movie(models.Model):
    catalog = models.ForeignKey(Catalog, on_delete=models.CASCADE, related_name="movies")
    title = models.CharField(max_length=200)
    year = models.PositiveIntegerField()
    genre = models.CharField(max_length=80)
    status = models.CharField(max_length=40, help_text="estado: disponible, vista, pendiente, etc.")
    personal_note = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return f"{self.title} ({self.year})"



