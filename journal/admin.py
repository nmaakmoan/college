from django.contrib import admin
from .models import StudyGroup, Subject, Student, Grade


@admin.register(StudyGroup)
class StudyGroupAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'group']


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):

    list_display = [
        'student',
        'subject',
        'value',
        'date'
    ]

    list_filter = ['subject', 'date']

    search_fields = [
        'student__user__last_name'
    ]