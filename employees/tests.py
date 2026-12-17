from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.test import TestCase

from employees.models import Employee, EmployeeSkill, Skill
from workplaces.models import Workplace


class EmployeeUserLinkTests(TestCase):
    def test_one_to_one_user(self):
        user = User.objects.create_user("u1", password="x")
        employee = Employee.objects.create(
            first_name="Иван", last_name="Петров", gender="M", user=user
        )
        self.assertEqual(employee.user, user)
        self.assertEqual(user.employee_profile, employee)

        with self.assertRaises(IntegrityError):
            Employee.objects.create(
                first_name="Пётр", last_name="Иванов", gender="M", user=user
            )


class SkillsTests(TestCase):
    def setUp(self):
        self.employee = Employee.objects.create(
            first_name="Анна", last_name="Смирнова", gender="F"
        )
        self.python = Skill.objects.create(name="Python")
        self.django = Skill.objects.create(name="Django")

    def test_several_skills_with_levels(self):
        EmployeeSkill.objects.create(employee=self.employee, skill=self.python, level=4)
        EmployeeSkill.objects.create(employee=self.employee, skill=self.django, level=2)
        self.assertEqual(self.employee.skills.count(), 2)
        self.assertEqual(self.employee.skills.get(skill=self.python).level, 4)

    def test_unique_employee_skill(self):
        EmployeeSkill.objects.create(employee=self.employee, skill=self.python, level=3)
        with self.assertRaises(IntegrityError):
            EmployeeSkill.objects.create(
                employee=self.employee, skill=self.python, level=1
            )

    def test_level_bounds(self):
        for bad in (0, 6):
            es = EmployeeSkill(employee=self.employee, skill=self.python, level=bad)
            with self.assertRaises(ValidationError):
                es.full_clean()

    def test_delete_employee_cascade(self):
        EmployeeSkill.objects.create(employee=self.employee, skill=self.python, level=3)
        self.employee.delete()
        self.assertEqual(EmployeeSkill.objects.count(), 0)
        self.assertEqual(Skill.objects.count(), 2)


class WorkplaceOneToOneTests(TestCase):
    def setUp(self):
        self.workplace = Workplace.objects.create(number=1, description="У окна")

    def test_one_employee_per_workplace(self):
        Employee.objects.create(
            first_name="Иван", last_name="Петров", gender="M", workplace=self.workplace
        )
        with self.assertRaises(IntegrityError):
            Employee.objects.create(
                first_name="Анна",
                last_name="Смирнова",
                gender="F",
                workplace=self.workplace,
            )

    def test_delete_workplace_sets_null(self):
        employee = Employee.objects.create(
            first_name="Иван", last_name="Петров", gender="M", workplace=self.workplace
        )
        self.workplace.delete()
        employee.refresh_from_db()
        self.assertIsNone(employee.workplace)

    def test_delete_user_sets_null(self):
        user = User.objects.create_user("u1", password="x")
        employee = Employee.objects.create(
            first_name="Иван", last_name="Петров", gender="M", user=user
        )
        user.delete()
        employee.refresh_from_db()
        self.assertIsNone(employee.user)
