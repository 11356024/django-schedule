from django.urls import path
from . import views

app_name = "schedule"  # 👈 必須設定 app_name，否則反向解析找不到 schedule: 命名空間 [1]

urlpatterns = [
    path("", views.course_list, name="list"),
    path("day/<int:weekday>/", views.course_by_day, name="by-day"),
    path("course/<str:name>/", views.course_detail, name="detail"),
    path("search/", views.search, name="search"),
    path("add/", views.add_course, name="add"),
    path("dashboard/", views.schedule_dashboard, name="dashboard"),
    path("select/<int:course_id>/", views.select_course, name="select-course"),
    path("drop/<int:course_id>/", views.drop_course, name="drop-course"),
]
