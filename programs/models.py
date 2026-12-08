from django.db import models


class Program(models.Model):

    DISCIPLINE_CHOICES = [
        ("boxing", "Boxing"),
        ("muay_thai", "Muay Thai"),
        ("kickboxing", "Kickboxing"),
        ("zumba", "Zumba"),
        ("fitness", "Fitness"),
        ("personal", "Personal Training"),
    ]

    name = models.CharField(max_length=200)

    discipline = models.CharField(
        max_length=30,
        choices=DISCIPLINE_CHOICES
    )

    description = models.TextField()

    duration = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to="programs/",
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name