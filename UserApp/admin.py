from django.contrib import admin
from .models import Profile, Like
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fields=["full_name","img","about","user"]
    
@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    fields=["author", "recipe"]