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



def index(request):
    listings = AuctionListings.objects.all()
    data = []

    for listing in listings:
        listing_bids = Bids.objects.filter(listing=listing)
        data.append({
            "listing": listing,
            "bids": listing_bids,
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
            category=category
        )

        Bids.objects.create(
            listing=listing,
            bidder=lister,
            amount=startingbid,
        )

        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/createlisting.html")
    

def listing(request, id):

    listing = AuctionListings.objects.get(id=id)

    return render(request, "auctions/listing.html", {"listing": listing})

    # to do 
    # list all the details about the item
    # add/remove item from the watchlist
    # bid on  the item
    # the bid must be at least large as starting bid and must be greater than other bids
    # if the bid doesnt work present user with error
    # if the user is the one created the listing user should be able to close the auction.
    # if it is closed, makes the highest bidder the winner and listing becomes inactive
    # if a user is signed in on a closed listing page, and the user has won that auction, the page should say so.
    # signed in users should be able to add comments on the listing page, page should show all the commetns


def bids(request):
    # to do
    # 

    pass



def comments(request):
    pass


