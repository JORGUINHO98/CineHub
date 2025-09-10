from django.core.management.base import BaseCommand
from movies.models import Catalog, Movie


class Command(BaseCommand):
    help = "Seed demo data for CineHub"

    def handle(self, *args, **options):
        catalog, _ = Catalog.objects.get_or_create(name="General", defaults={"description": "Catálogo general"})
        movies = [
            {"title": "Inception", "year": 2010, "genre": "Sci-Fi", "status": "disponible"},
            {"title": "Parasite", "year": 2019, "genre": "Thriller", "status": "vista"},
            {"title": "Spirited Away", "year": 2001, "genre": "Animation", "status": "pendiente"},
        ]
        created = 0
        for m in movies:
            _, was_created = Movie.objects.get_or_create(catalog=catalog, title=m["title"], year=m["year"], defaults={
                "genre": m["genre"],
                "status": m["status"],
            })
            if was_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Seeded {created} movies"))



