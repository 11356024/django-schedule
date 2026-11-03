from django.http import HttpResponse, Http404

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