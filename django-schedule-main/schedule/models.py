from django.db import models

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """自訂 User 模型，區分學生、教師與行政人員身份"""

    class Role(models.TextChoices):
        STUDENT = "student", "學生"
        TEACHER = "teacher", "教師"
        ADMIN = "admin", "行政人員"

    role = models.CharField(
        "帳號身份",
        max_length=10,
        choices=Role.choices,
        default=Role.STUDENT,
    )

    class_group = models.ForeignKey(
        "ClassGroup",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="所屬班級",
        related_name="students",
    )


class ClassGroup(models.Model):
    """班級模型"""

    name = models.CharField("班級名稱", max_length=50, unique=True)
    required_elective_hours = models.PositiveIntegerField(
        "選修時數門檻", default=9
    )

    class Meta:
        verbose_name = "班級"

    def __str__(self):
        return self.name


class Course(models.Model):
    """課程模型"""

    DAY_CHOICES = [(i, f"星期 {i}") for i in range(1, 8)]

    name = models.CharField("課程名稱", max_length=100)
    teacher = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="授課教師",
    )
    day = models.PositiveIntegerField("上課星期", choices=DAY_CHOICES)
    period = models.CharField("節次 (如 3-4)", max_length=20)
    hours = models.PositiveIntegerField("學分數/時數", default=2)
    room = models.CharField("教室", max_length=50, default="未指定")
    is_compulsory = models.BooleanField("是否為必修課", default=False)
    target_class = models.ForeignKey(
        ClassGroup,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="必修指定班級",
    )

    class Meta:
        verbose_name = "課程"

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    """學生選課紀錄"""

    student = models.ForeignKey(
        User, on_delete=models.CASCADE, verbose_name="學生"
    )
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, verbose_name="課程"
    )
    enrolled_at = models.DateTimeField("選課時間", auto_now_add=True)

    class Meta:
        unique_together = ("student", "course")
