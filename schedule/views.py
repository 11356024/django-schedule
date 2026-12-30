from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404  # 👈 補上 HttpResponse 匯入
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db.models import Sum, Q

from .models import Course, Enrollment

# 模組層級的課表資料（目前進度先以 Python 記憶體結構模擬）
COURSES = [
    {"id": 1, "name": "Django Web 開發", "day": 1, "period": "3-4", "teacher": "王老師", "room": "電腦教室 A"},
    {"id": 2, "name": "演算法", "day": 3, "period": "1-2", "teacher": "李老師", "room": "工程館 101"},
    {"id": 3, "name": "資料庫系統", "day": 5, "period": "5-6", "teacher": "陳老師", "room": "資工館 203"},
]

def course_list(request):
    
    lines = ["=== 我的個人課表 ==="]
    for c in COURSES:
        lines.append(f"[{c['id']}] 星期{c['day']} 第{c['period']}節：{c['name']}（教師：{c['teacher']} / 教室：{c['room']}）")
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")

def course_by_day(request, weekday):
   
    if weekday < 1 or weekday > 7:
        raise Http404("星期參數無效，請輸入 1 至 7")
    matches = [c for c in COURSES if c["day"] == weekday]
    lines = [f"=== 星期 {weekday} 課表清單 ==="]
    if not matches:
        lines.append("當日無排課")
    else:
        for c in matches:
            lines.append(f"第 {c['period']} 節：{c['name']}（教師：{c['teacher']} / 教室：{c['room']}）")
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")

def course_detail(request, name):
    
    match = next((c for c in COURSES if c["name"] == name), None)
    if not match:
        raise Http404(f"找不到課程：{name}")
    content = f"課程：{match['name']}\n時間：星期{match['day']} 第{match['period']}節\n教師：{match['teacher']}\n教室：{match['room']}"
    return HttpResponse(content, content_type="text/plain; charset=utf-8")

def search(request):
    
    q = request.GET.get("q", "").strip()
    if not q:
        return HttpResponse("請提供搜尋關鍵字，例如：?q=Django", content_type="text/plain; charset=utf-8")
    matches = [c for c in COURSES if q.lower() in c["name"].lower() or q.lower() in c["teacher"].lower()]
    lines = [f"=== 搜尋結果（關鍵字：{q}）==="]
    if not matches:
        lines.append("查無符合課程")
    else:
        for c in matches:
            lines.append(f"星期{c['day']} 第{c['period']}節：{c['name']} - {c['teacher']}")
    return HttpResponse("\n".join(lines), content_type="text/plain; charset=utf-8")

def add_course(request):
    
    name = request.GET.get("name")
    day = request.GET.get("day")
    period = request.GET.get("period", "1-2")
    teacher = request.GET.get("teacher", "未指定")
    room = request.GET.get("room", "未指定")
    
    if not name or not day:
        return HttpResponse("缺少必要參數：請提供 name 與 day", status=400, content_type="text/plain; charset=utf-8")
    try:
        day_int = int(day)
        if day_int < 1 or day_int > 7:
            return HttpResponse("day 必須在 1 至 7 之間", status=400, content_type="text/plain; charset=utf-8")
    except ValueError:
        return HttpResponse("day 必須為整數", status=400, content_type="text/plain; charset=utf-8")
        
    new_c = {"id": len(COURSES) + 1, "name": name, "day": day_int, "period": period, "teacher": teacher, "room": room}
    COURSES.append(new_c)
    return HttpResponse(f"已成功新增課程：[{new_c['id']}] {new_c['name']}", content_type="text/plain; charset=utf-8")
# 1. 個人儀表板 (依角色分流)
@login_required
def schedule_dashboard(request):
    user = request.user
    
    # 學生角色：顯示個人選課清單與總時數
    if getattr(user, 'role', '') == 'student' or not user.is_staff:
        enrollments = Enrollment.objects.filter(student=user).select_related('course')
        total_hours = enrollments.aggregate(Sum('course__hours'))['course__hours__sum'] or 0
        
        return render(request, "schedule/dashboard_student.html", {
            "enrollments": enrollments,
            "total_hours": total_hours,
        })
    # 教師/管理者角色：顯示開課總表
    else:
        courses = Course.objects.all()
        return render(request, "schedule/dashboard_teacher.html", {
            "courses": courses,
        })


# 2. 加選課程 (含衝堂比對)
@login_required
@require_POST
def select_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    user = request.user
    
    # 檢查是否重複加選
    if Enrollment.objects.filter(student=user, course=course).exists():
        messages.warning(request, f"您已經選過【{course.name}】囉！")
        return redirect("schedule:list")

    # 時間衝堂比對
    enrolled_courses = Course.objects.filter(enrollment__student=user)
    for enrolled in enrolled_courses:
        if enrolled.day == course.day and (enrolled.start_period <= course.end_period and enrolled.end_period >= course.start_period):
            messages.error(
                request, 
                f"選課失敗：【{course.name}】與已選課程【{enrolled.name}】(星期{enrolled.day} 第{enrolled.start_period}~{enrolled.end_period}節) 時間衝堂！"
            )
            return redirect("schedule:list")

    # 新增選課紀錄
    Enrollment.objects.create(student=user, course=course)
    messages.success(request, f"成功加選【{course.name}】！")
    return redirect("schedule:dashboard")


# 3. 退選課程
@login_required
@require_POST
def drop_course(request, course_id):
    enrollment = get_object_or_404(Enrollment, student=request.user, course_id=course_id)
    course_name = enrollment.course.name
    enrollment.delete()
    messages.success(request, f"已成功退選【{course_name}】。")
    return redirect("schedule:dashboard")