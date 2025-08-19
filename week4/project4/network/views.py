from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from django.http import JsonResponse
from .models import User
from .models import Post
from .models import Likes
from .models import Followers
import json
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.core.serializers import serialize
from django.utils.timezone import localtime
from django.core.paginator import Paginator


def index(request):
    return render(request, "network/index.html")


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "network/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "network/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "network/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "network/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "network/register.html")



@csrf_exempt
@login_required
def submitpost(request):

    if request.method != "POST":
        return JsonResponse({"error": "POST request required."}, status=400)


    try:
        data = json.loads(request.body)

        poster = request.user
        
        if poster == "":
            return JsonResponse({
                "error": "At last one poster is required."
            }, status=400)
        
        posttext = data.get('posttext')

        if posttext == "":
            return JsonResponse({
                "error": "Post can't be empty."
            }, status=400)
        
        Post.objects.create(poster=poster, posttext=posttext)
        return JsonResponse({"message": "Post created successfully"}, status=201)
    

    except:
        return JsonResponse({"message": "Post couldnt be created"}, status=400)





@csrf_exempt
@login_required
def getposts(request):
    if request.method != "GET":
        return JsonResponse({"error": "GET request required."}, status=400)
    

    page_number = request.GET.get("page", 1)

    posts = Post.objects.all().order_by("-timeofpost")

    paginator = Paginator(posts, 10)
    page_obj = paginator.get_page(page_number)

    data = {
        "posts": [
            {
                "id": post.id,
                "poster": post.poster.username,
                "posttext": post.posttext,
                "timeofpost": localtime(post.timeofpost).strftime("%Y-%m-%d %H:%M:%S"),
            }
            for post in page_obj
        ],
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous(),
        "num_pages": paginator.num_pages,
        "current_page": page_obj.number,
    }
    return JsonResponse(data, safe=False)




@csrf_exempt
@login_required
def getfollowing(request):

    if request.method != "GET":
        return JsonResponse({"error": "GET request required."}, status=400)
    
    page_number = request.GET.get("page", 1)

    

    
    following_users = User.objects.filter(
        id__in=Followers.objects.filter(followers=request.user).values("followed")
    )
    posts = Post.objects.filter(poster__in=following_users).order_by("-timeofpost")

    paginator = Paginator(posts, 10)
    page_obj = paginator.get_page(page_number)


    data = {
        "posts": [
            {
                "id": post.id,
                "poster": post.poster.username,
                "posttext": post.posttext,
                "timeofpost": localtime(post.timeofpost).strftime("%Y-%m-%d %H:%M:%S"),
            }
            for post in page_obj
        ],
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous(),
        "num_pages": paginator.num_pages,
        "current_page": page_obj.number,
    }
    return JsonResponse(data, safe=False)



@csrf_exempt
@login_required
def getprofile(request):
    if request.method != "GET":
        return JsonResponse({"error": "GET request required."}, status=400)
    
    user = request.user
    data = {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "date_joined": localtime(user.date_joined).strftime("%Y-%m-%d %H:%M:%S"),
    }

    return JsonResponse(data, safe=False)

