from django.db import models
from django.contrib.auth.models import User


class StudyGroup(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Student(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    group = models.ForeignKey(
        StudyGroup,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.user.username


class Grade(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE
    )

    value = models.IntegerField()

    date = models.DateField(auto_now_add=True)

class Meta:
    ordering = ['-date']
    verbose_name = 'Оценка'
    verbose_name_plural = 'Оценки'

    def __str__(self):
        return f"{self.student} - {self.value}"