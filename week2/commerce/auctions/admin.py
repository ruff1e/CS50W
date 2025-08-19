from django.contrib import admin
from .models import User, AuctionListings, Bids, Comments, Watchlist


admin.site.register(User)
admin.site.register(AuctionListings)
admin.site.register(Bids)
admin.site.register(Comments)
admin.site.register(Watchlist)
# Register your models here.
