from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wiki/", views.search, name="search"),
    path("wiki/add", views.add_entry, name="add_entry"),
    path("wiki/edit", views.edit_page, name="edit_page"),
    path("wiki/random", views.random_page, name="random_page"),
    path("wiki/<str:name>", views.entry_page, name="entry_page"),
    
]
