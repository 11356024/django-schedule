from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Course, Enrollment

# 1. 註冊自訂 User 模型（並把 role 顯示在後台）
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ("username", "email", "role", "is_staff")
    fieldsets = UserAdmin.fieldsets + (
        ("角色設定", {"fields": ("role",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("角色設定", {"fields": ("role",)}),
    )

# 2. 註冊 Course (課程) 模型
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "teacher", "day", "start_period", "end_period", "hours")
    list_filter = ("day", "teacher")
    search_fields = ("name", "teacher")

# 3. 註冊 Enrollment (選課紀錄) 模型
@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "course", "created_at")
    list_filter = ("course", "created_at")
