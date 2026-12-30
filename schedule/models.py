from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. 自訂 User 模型（支援學生與教師角色分流）
class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "student", "學生"
        TEACHER = "teacher", "教師"

    role = models.CharField(
        "角色",
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )

# 2. 課程模型
class Course(models.Model):
    name = models.CharField("課程名稱", max_length=100)
    teacher = models.CharField("授課教師", max_length=50)
    day = models.IntegerField("星期幾(1-7)")
    start_period = models.IntegerField("開始節次")
    end_period = models.IntegerField("結束節次")
    hours = models.IntegerField("時數", default=2)

    def __str__(self):
        return self.name

# 3. 選課紀錄模型
class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="學生")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="課程")
    created_at = models.DateTimeField("加選時間", auto_now_add=True)

    class Meta:
        unique_together = ("student", "course")  # 防止重複選相同的課

    def __str__(self):
        return f"{self.student.username} - {self.course.name}"