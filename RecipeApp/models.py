from django.db import models
from UserApp.models import Profile
from django.db.models import Avg, Count
from datetime import datetime
today=datetime.now().strftime("%H_%M_%S_%d_%m_%Y")
def step_img(instance: "Steps", filename:str):
    return f"steps/{instance.name} {today}/{filename}"

def recipe_img(instance: "Recipe", filename:str):
    return f"recipe/{instance.name} {today}/{filename}"

class Steps(models.Model):
    recipe=models.ForeignKey(to="Recipe", on_delete=models.CASCADE, related_name="steps")
    name=models.CharField(max_length=250)
    definition=models.TextField()
    img=models.ImageField(blank=True, null=True, upload_to=step_img)
    order=models.PositiveIntegerField()
    class Meta:
        ordering = ['order']
    def __str__(self):
        return f"{self.pk}) {self.name}-{self.recipe.name}-{self.order}"
    
class Ingredients(models.Model):
    recipe=models.ForeignKey(to="Recipe", on_delete=models.CASCADE, related_name="ingredients")
    name=models.CharField(max_length=100)
    unit=models.CharField(max_length=100)
    quantity=models.IntegerField(default=1)
    def __str__(self):
        return f"{self.name}-{self.unit}-{self.quantity}"
class Category(models.Model):
    name=models.CharField(max_length=100)
    def __str__(self):
        return f"{self.pk}-{self.name}"

difficulty_choices=[("Easy","Easy"), ("Medium","Medium"), ("Hard","Hard")]
class Recipe(models.Model):
    name=models.CharField(max_length=250)
    description=models.TextField()
    image=models.ImageField(blank=True, null=True, upload_to=recipe_img)
    author=models.ForeignKey(to=Profile, on_delete=models.PROTECT)
    cook_time=models.IntegerField()
    difficulty=models.CharField(max_length=10, choices=difficulty_choices, default="medium")
    categories=models.ManyToManyField(to=Category)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    comment_count=models.PositiveIntegerField(default=0)
    rating=models.DecimalField(decimal_places=1, max_digits=2, default=0)
    def __str__(self):
        return f"{self.pk}) {self.name}-{self.author.full_name}-{self.updated}"
    def update_stats(self):
        agg = self.comment.aggregate(
            avg=Avg('rate'),
            count=Count('id')
        )
        self.rating = agg['avg'] if agg['avg'] else 0
        self.comment_count = agg['count']
        self.save(update_fields=['rating', 'comment_count'])
    
class Comment(models.Model):
    recipe=models.ForeignKey(to=Recipe, on_delete=models.CASCADE, related_name="comment")
    author=models.ForeignKey(to=Profile, on_delete=models.CASCADE)
    text=models.TextField()
    rate=models.IntegerField(default=5)
    date=models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.pk}) {self.author.full_name}-{self.recipe.name}-{self.rate}"
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.recipe.update_stats()

    def delete(self, *args, **kwargs):
        recipe = self.recipe
        super().delete(*args, **kwargs)
        recipe.update_stats()

