from django.contrib import admin
from .models import Steps, Ingredients, Category, Recipe, Comment
@admin.register(Steps)
class StepsAdmin(admin.ModelAdmin):
    fields=["recipe", "name", "definition", "img", "order"]
    
@admin.register(Ingredients)
class IngredientsAdmin(admin.ModelAdmin):
    fields=["recipe", "name", "unit", "quantity"]

@admin.register(Category)
class IngredientsAdmin(admin.ModelAdmin):
    fields=["name"]
    
@admin.register(Recipe)
class IngredientsAdmin(admin.ModelAdmin):
    fields=["name", "description", "image", "author", "cook_time", "difficulty", "categories"]
    filter_horizontal=["categories"]
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    fields=["author", "recipe", "text", "rate"]

     