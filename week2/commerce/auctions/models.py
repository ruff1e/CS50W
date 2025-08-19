from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid



class User(AbstractUser):
    pass


class AuctionListings(models.Model):
    id = models.UUIDField(primary_key=True, blank=False, default=uuid.uuid4, editable=False,)
    
    lister = models.ForeignKey(User, on_delete=models.CASCADE, related_name="listings")
    title = models.TextField(max_length=255)
    description = models.TextField()
    image = models.URLField(blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, null=True)
    watchers = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    startingbid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currentbid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    isactive = models.BooleanField(default=True)
    winner = models.ForeignKey(User, on_delete=models.CASCADE, blank=True, null=True, related_name="winner")

    def __str__(self):
        return self.title



class Bids(models.Model):
    listing = models.ForeignKey(AuctionListings, on_delete=models.CASCADE, related_name="bids")
    bidder = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bids")
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)



class Comments(models.Model):
    listing = models.ForeignKey(AuctionListings, on_delete=models.CASCADE, related_name="comments")
    commenter = models.ForeignKey(User, on_delete=models.CASCADE)
    comment = models.TextField()
    timeofcomment = models.DateTimeField(auto_now_add=True)



class Watchlist(models.Model):
    items = models.ForeignKey(AuctionListings, on_delete=models.CASCADE)
    watcher = models.ForeignKey(User, on_delete=models.CASCADE)
    inWatchlist = models.BooleanField(default=False)
