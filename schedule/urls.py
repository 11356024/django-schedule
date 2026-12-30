from django.urls import path
from . import views

app_name = "schedule"  # 設定命名空間 (namespace)

urlpatterns = [
    # 1. 課程列表 (首頁)
    path("", views.course_list, name="list"),
    
    # 2. 依星期篩選
    path("day/<int:weekday>/", views.course_by_day, name="by_day"),
    
    # 3. 課程詳細頁面
    path("course/<str:name>/", views.course_detail, name="detail"),
    
    # 4. 搜尋課程
    path("search/", views.search, name="search"),
    
    # 5. 新增課程
    path("add/", views.add_course, name="add"),
    
    # 6. 個人儀表板 (學生/教師角色分流)
    path("dashboard/", views.schedule_dashboard, name="dashboard"),
    
    # 7. 加選課程
    path("select/<int:course_id>/", views.select_course, name="select"),
    
    # 8. 退選課程
    path("drop/<int:course_id>/", views.drop_course, name="drop"),
]
