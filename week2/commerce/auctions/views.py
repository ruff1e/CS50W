from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from .models import AuctionListings
import uuid
from django.db import models
from django.contrib.auth.decorators import login_required
from .models import User
from .models import Bids
from .models import Watchlist
from .models import Comments
from django.utils import timezone



def index(request):
    listings = AuctionListings.objects.all()
    data = []

    for listing in listings:
        data.append({
            "listing": listing,
        })

    return render(request, "auctions/index.html", {"data": data})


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
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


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
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")


@login_required
def createlisting(request):

    if request.method == "POST":
        title = request.POST["title"]
        description = request.POST["description"]
        image = request.POST.get("image", "")
        category = request.POST.get("category", "")
        startingbid = request.POST["startingbid"]
        lister = request.user


        listing = AuctionListings.objects.create(
            lister=lister,
            title=title,
            description=description,
            image=image,
            category=category,
            startingbid=startingbid,
            currentbid=startingbid,
        )

        Bids.objects.create(
            listing=listing,
            bidder=lister,
            amount = startingbid
        )

        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/createlisting.html")
    

def listing(request, id):

    listing = AuctionListings.objects.get(id=id)
    currentuser = request.user
    inwatchlist = Watchlist.objects.filter(items=listing, watcher=currentuser).exists()

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "inWatchlist": inwatchlist,
        "currentuser": currentuser,
        "comments": listing.comments.all(),


        })

def endauction(request, id):
    try:
        listing = AuctionListings.objects.get(id=id)
        bids = Bids.objects.filter(listing=listing)
        highestbidder = None
        for bid in bids:
            if bid.amount == listing.currentbid:
                highestbidder= bid.bidder

        AuctionListings.objects.filter(id=id).update(winner=highestbidder, isactive=False)
        return HttpResponseRedirect(reverse("watchlist"))
    
    except:
        return HttpResponseRedirect(reverse("index"))





@login_required
def watch(request):
    try:
        watcher = request.user
        watchlist_items = Watchlist.objects.filter(watcher=watcher, items__isnull=False)

        return render(request, "auctions/watchlist.html", {"data": watchlist_items})

    except Exception as e:
        return HttpResponse(f"Error: {e}")




@login_required
def watchlist(request, id):
    if request.method == "POST":
        item = AuctionListings.objects.get(id=id)
        watcher = request.user
        inwatchlist = Watchlist.objects.filter(items = item, watcher = watcher).exists()


        if inwatchlist == False:
            Watchlist.objects.create(
                items = item,
                watcher = watcher,
                inWatchlist = True,
            )

        else :
            Watchlist.objects.filter(items = item, watcher = watcher).delete()

        return HttpResponseRedirect(reverse("index"))

    return HttpResponseRedirect(reverse("index"))






@login_required
def bids(request, id):

    if request.method == "POST":

        listing = AuctionListings.objects.get(id=id)
        newbid = float(request.POST["bid"])
        bidder = request.user

        startingbid = listing.startingbid
        currentbid = listing.currentbid


        if newbid > currentbid and newbid >= startingbid:

            Bids.objects.create(
                listing=listing,
                amount=newbid,
                bidder=bidder,
            )
            AuctionListings.objects.filter(id=id).update(currentbid=newbid)

            return HttpResponseRedirect(reverse("index"))
        
        else:
            return HttpResponse("Errorr")





@login_required
def comments(request, id):
    if request.method == "POST":
        listing = AuctionListings.objects.get(id=id)
        text = request.POST.get("comment", "").strip()

        if text:
            Comments.objects.create(
                listing=listing,
                commenter=request.user,
                comment=text,
                timeofcomment=timezone.now()
            )

    return HttpResponseRedirect(reverse("listing", args=[id]))



def categories(request):
    categories = AuctionListings.objects.values_list("category", flat=True).distinct()
    return render(request, "auctions/categories.html", {
        "categories": categories
    })

def category(request, name):
    listings = AuctionListings.objects.filter(category=name, isactive=True)
    return render(request, "auctions/category.html", {
        "category": name,
        "listings": listings
    })