from django.db import models

from workplaces.models import Workplace


class Employee(models.Model):
    GENDER_CHOICES = [
        ("M", "Мужской"),
        ("F", "Женский"),
    ]

    first_name = models.CharField("Имя", max_length=100)
    last_name = models.CharField("Фамилия", max_length=100)
    gender = models.CharField("Пол", max_length=1, choices=GENDER_CHOICES)
    experience_days = models.PositiveIntegerField("Стаж (дни)", default=0)
    skills = models.TextField("Навыки", blank=True)
    workplace = models.ForeignKey(
        Workplace,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Рабочее место",
    )

    def __str__(self):
        return f"{self.last_name} {self.first_name}"
