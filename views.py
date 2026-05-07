from django.shortcuts import render
import markdown2
import random
from . import util

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html", {
            "message": "هذه الصفحة غير موجودة."
        })
    return render(request, "encyclopedia/entry.html", {
        "title": title,
        "content": markdown2.markdown(content)
    })

def search(request):
    query = request.GET.get('q')
    entries = util.list_entries()
    
    # إذا كان البحث يطابق اسم مقال بالضبط
    if query in entries:
        from django.shortcuts import redirect
        return redirect("entry", title=query)
    
    # إذا كان البحث جزء من اسم مقال (مقترحات)
    recommendations = [e for e in entries if query.lower() in e.lower()]
    
    return render(request, "encyclopedia/index.html", {
        "entries": recommendations,
        "search": True,
        "query": query
    })

def new_page(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        
        # التأكد إذا كان المقال موجوداً مسبقاً
        if util.get_entry(title):
            return render(request, "encyclopedia/error.html", {
                "message": "هذا العنوان موجود بالفعل، اختر عنواناً آخر."
            })
        
        # حفظ المقال الجديد
        util.save_entry(title, content)
        from django.shortcuts import redirect
        return redirect("entry", title=title)

    return render(request, "encyclopedia/new_page.html")

def random_page(request):
    entries = util.list_entries()
    selected_page = random.choice(entries)
    from django.shortcuts import redirect
    return redirect("entry", title=selected_page)