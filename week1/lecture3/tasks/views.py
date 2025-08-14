from django.shortcuts import render
tasks = ["asd1" , "asd2", "asd3"]
# Create your views here.
def index(request):
    return render(request, "tasks/index.html", {
        "tasks": tasks
    })

def add(request):
    return render(request, "tasks/add.html")