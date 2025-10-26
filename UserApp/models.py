from django.db import models
from django.contrib.auth.models import User
def img_file(instance:"Profile", filename:str):
    return f"avatar/{instance.user.username}/{filename}"

class Profile(models.Model):
    full_name=models.CharField(max_length=150)
    img=models.ImageField(blank=True, null=True, upload_to=img_file)
    about=models.TextField(blank=True, null=True)
    user=models.OneToOneField(to=User, on_delete=models.PROTECT)
    def __str__(self):
        return f"{self.pk}) {self.user.username}"

class Like(models.Model):
    author=models.ForeignKey(to=Profile, on_delete=models.CASCADE)
    recipe=models.ForeignKey(to="RecipeApp.Recipe", on_delete=models.CASCADE)
    def __str__(self):
        return f"{self.pk}) {self.author.full_name}-{self.recipe.name}"