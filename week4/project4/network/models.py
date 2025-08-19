from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    pass




class Post(models.Model):
    poster = models.ForeignKey(User, on_delete=models.CASCADE)
    posttext = models.TextField()
    timeofpost = models.DateTimeField(auto_now_add=True)




class Likes(models.Model):
    likedpost = models.ForeignKey(Post, on_delete=models.CASCADE)
    liker = models.ForeignKey(User, on_delete=models.CASCADE)




class Followers(models.Model):
    followers = models.ForeignKey(User, on_delete=models.CASCADE, related_name="following", null=True, blank=True)
    followed = models.ForeignKey(User, on_delete=models.CASCADE, related_name="followers", null=True, blank=True)