from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("register", views.register, name="register"),
    path("createlisting", views.createlisting, name="createlisting"),
    path("listing/<uuid:id>", views.listing, name="listing"),
    path("watchlist", views.watch, name="watch"),
    path("bid/<uuid:id>", views.bids, name="bid"),
    path("watchlist/<uuid:id>", views.watchlist, name="watchlist"),
    path("endauction/<uuid:id>", views.endauction, name="endauction"),
    path("comments/<uuid:id>", views.comments, name="comments"),
    path("categories", views.categories, name="categories"),
    path("category/<str:name>", views.category, name="category"),
    



]
