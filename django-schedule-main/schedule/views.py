from django.shortcuts import render, get_object_or_404, redirect
from .models import Course

# 1. 課程列表 (對應 name="list")
def course_list(request):
    courses = Course.objects.all()
    return render(request, "schedule/course_list.html", {"courses": courses})

# 2. 按上課星期篩選課程 (對應 name="by-day")
def course_by_day(request, weekday):
    courses = Course.objects.filter(day=weekday)
    return render(request, "schedule/course_list.html", {
        "courses": courses,
        "selected_day": weekday,
    })

# 3. 課程詳細資訊頁面 (對應 name="detail")
def course_detail(request, name):
    course = get_object_or_404(Course, name=name)
    return render(request, "schedule/course_detail.html", {"course": course})

# 4. 搜尋課程 (對應 name="search")
def search(request):
    query = request.GET.get("q", "")
    courses = Course.objects.filter(name__icontains=query) if query else Course.objects.all()
    return render(request, "schedule/course_list.html", {
        "courses": courses,
        "query": query,
    })

# 5. 新增課程頁面 (對應 name="add")
def add_course(request):
    return render(request, "schedule/course_list.html")