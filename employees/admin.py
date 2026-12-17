from django.contrib import admin

from .models import Employee, EmployeeSkill, Skill


class EmployeeSkillInline(admin.TabularInline):
    model = EmployeeSkill
    extra = 1
    verbose_name = "Навык сотрудника"


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "last_name",
        "first_name",
        "gender",
        "experience_days",
        "user",
        "workplace",
    )
    search_fields = ("last_name", "first_name")
    list_filter = ("gender", "workplace")
    inlines = (EmployeeSkillInline,)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
