from django.shortcuts import render
from . import util
import markdown
import random


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def convert_md_to_html(title):
    content = util.get_entry(title)
    markdowner = markdown.Markdown()
    if content == None:
        return None
    else:
        return markdowner.convert(content)


def entry_page(request, name):
    if name in util.list_entries():
        return render(request, "encyclopedia/entry.html", {
            "entry_page": convert_md_to_html(name),
            "title": name
        })

    else:
        return render(request, "encyclopedia/error.html", {
            "error_message": "the website your looking does not exist."
        })


def search(request):
    results = []
    query = request.GET.get("q", "").strip()

    if not query:
        return render(request, "encyclopedia/index.html")
    

    if query in util.list_entries():
        return render(request, "encyclopedia/search.html", {
            "search_page": convert_md_to_html(query)
        })
    
    try:
        for entry in util.list_entries():
            if query.lower() in entry.lower():
                results.append(entry)
        return render(request, "encyclopedia/index.html", {
            "entries": results
                })
    except:
        return render(request, "encyclopedia/error.html")
    


def add_entry(request):

    if request.method == 'GET':
        return render(request, "encyclopedia/add_entry.html")
    
    if request.method == 'POST':
        title = request.POST["title"]
        content = request.POST["content"]

        if title not in util.list_entries():
            util.save_entry(title, content)
        else:
            return render(request, "encyclopedia/error.html", {
                "error_message": "This entry alreadys exists."
            })
        
    return entry_page(request, name=title)


def edit_page(request):
    
    if request.method == 'GET':
        title = request.GET.get("title")
        if not title:
            return render(request, "encyclopedia/error.html", {
                "error_message": "No title provided for editing."
            })
        content = util.get_entry(title)
        if content is None:
            return render(request, "encyclopedia/error.html", {
                "error_message": "Entry does not exist."
            })
        return render(request, "encyclopedia/edit_page.html", {
            "title": title,
            "content": content
        })
    elif request.method == 'POST':
        title = request.POST.get("title")
        content = request.POST.get("content")
        if title and content is not None:
            util.save_entry(title, content)
            return entry_page(request, name=title)
        else:
            return render(request, "encyclopedia/error.html", {
                "error_message": "Couldn't save it. Title or content missing."
            })
    else:
        return render(request, "encyclopedia/error.html", {
            "error_message": "Invalid request method."
        })

def random_page(request):
    page = random.choice(util.list_entries())

    try:
        return entry_page(request, name=page)


    except:
            return render(request, "encyclopedia/error.html", {
                "error_message": "Coulnd't find the page."
            })

