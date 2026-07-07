from decimal import Decimal
import random

from django.core.management.base import BaseCommand
from faker import Faker

from main.models import Author, Category, Book


fake = Faker()


class Command(BaseCommand):
    help = "Generate fake data"

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING("Deleting old data..."))

        Book.objects.all().delete()
        Author.objects.all().delete()
        Category.objects.all().delete()

        self.stdout.write(self.style.SUCCESS("Creating authors..."))

        authors = []
        for _ in range(10):
            author = Author.objects.create(
                full_name=fake.name(),
                email=fake.unique.email(),
                birth_date=fake.date_of_birth(minimum_age=20, maximum_age=80),
            )
            authors.append(author)

        self.stdout.write(self.style.SUCCESS("Creating categories..."))

        category_names = [
            "Programming",
            "Science",
            "History",
            "Business",
            "Education",
            "Sport",
            "Technology",
            "Health",
        ]

        categories = []

        for name in category_names:
            category = Category.objects.create(name=name)
            categories.append(category)

        self.stdout.write(self.style.SUCCESS("Creating books..."))

        for _ in range(50):
            book = Book.objects.create(
                title=fake.sentence(nb_words=4),
                description=fake.text(max_nb_chars=300),
                price=Decimal(str(round(random.uniform(10, 200), 2))),
                pages=random.randint(80, 900),
                published_date=fake.date_between(start_date="-10y", end_date="today"),
                author=random.choice(authors),
            )

            book.categories.set(
                random.sample(
                    categories,
                    random.randint(1, 3)
                )
            )

        self.stdout.write(
            self.style.SUCCESS("✅ Fake data created successfully!")
        )