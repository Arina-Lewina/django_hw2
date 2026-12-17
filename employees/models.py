from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from workplaces.models import Workplace


class Employee(models.Model):
    GENDER_CHOICES = [
        ("M", "Мужской"),
        ("F", "Женский"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="employee_profile",
        verbose_name="Пользователь",
    )
    first_name = models.CharField("Имя", max_length=100)
    last_name = models.CharField("Фамилия", max_length=100)
    gender = models.CharField("Пол", max_length=1, choices=GENDER_CHOICES)
    experience_days = models.PositiveIntegerField("Стаж (дни)", default=0)
    workplace = models.OneToOneField(
        Workplace,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="employee",
        verbose_name="Рабочее место",
    )

    class Meta:
        ordering = ["last_name", "first_name"]
        verbose_name = "Сотрудник"
        verbose_name_plural = "Сотрудники"

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


class Skill(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Навык"
        verbose_name_plural = "Навыки"

    def __str__(self):
        return self.name


class EmployeeSkill(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name="skills",
        verbose_name="Сотрудник",
    )
    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE,
        related_name="employees",
        verbose_name="Навык",
    )
    level = models.PositiveSmallIntegerField(
        "Уровень освоения",
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="От 1 (новичок) до 5 (эксперт)",
    )

    class Meta:
        ordering = ["employee", "skill"]
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "skill"],
                name="unique_employee_skill",
            ),
        ]
        verbose_name = "Навык сотрудника"
        verbose_name_plural = "Навыки сотрудников"

    def __str__(self):
        return f"{self.employee} — {self.skill} (ур. {self.level})"
