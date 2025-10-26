from django.shortcuts import get_object_or_404, redirect, render
from django.views import View
from .models import Recipe, Comment, Ingredients, Steps
import random
from UserApp.models import Profile
from django.urls import reverse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
class MainPage(View):
    def get(self, request):
        ids = list(Recipe.objects.values_list("pk", flat=True))
        if len(ids) <= 3:
            random_ids = ids
        else:
            random_ids = random.sample(ids, 3)
        random_obj = Recipe.objects.filter(pk__in=random_ids).all()
        popular_obj = Recipe.objects.all().order_by("-rating")[:6]

        context = {
            "random_recipes": list(random_obj),
            "popular_recipes": list(popular_obj),
        }
        return render(request, "index.html", context)

    
class RecipePage(View):
    def get(self, request):
        return render(request=request, template_name="catalog.html")
    def post(self, request):
        print(request.POST)
        return render(request=request, template_name="catalog.html")
        

class RecipeAddPage(View):
    def get(self, request):
        return render(request=request, template_name="add.html")
    
    def post(self, request):
        recipe_name=request.POST.get("recipe_name")
        description=request.POST.get("description")
        cooking_time=request.POST.get("cooking_time")
        difficulty=request.POST.get("difficulty")
        step_titles=(request.POST.getlist("step_titles"))
        step_instructions=(request.POST.getlist("step_instructions"))
        ingredient_names=(request.POST.getlist("ingredient_names"))
        ingredient_amounts=(request.POST.getlist("ingredient_amounts"))
        ingredient_units=(request.POST.getlist("ingredient_units"))
        main_image=request.FILES.get("main_image")
        step_images=(request.FILES.getlist("step_images"))
        steps=list(zip(step_titles, step_instructions, step_images))
        ingredients=list(zip(ingredient_names,ingredient_amounts, ingredient_units ))
        author=Profile.objects.get(user=request.user)
        recipe_obj=Recipe.objects.create(name=recipe_name, description=description, cook_time=cooking_time, difficulty=difficulty, image=main_image, author=author)
        for name, amount, units in ingredients:
            Ingredients.objects.create(recipe=recipe_obj ,name=name, quantity=amount, unit=units)
            recipe_obj.save()
        order=1
        for name, definition, img in steps:
            Steps.objects.create(recipe=recipe_obj, name=name, definition=definition, img=img, order=order)
            order+=1
            recipe_obj.save()
        print(recipe_obj)
        return render(request=request, template_name="add.html")
        
    
class RecipeDeletePage(View):
    def post(self, request,pk):
        Recipe.objects.filter(pk=pk).delete()
        return redirect(reverse("main"))

class RecipeDetailPage(View):
    def get(self, request, pk):
        recipe = get_object_or_404(Recipe, pk=pk) 
        context = {
            "recipe": recipe
        }
        return render(request, "detail.html", context)
    def post(self, request, pk):
        rating=int(request.POST.get("rating"))
        text=request.POST.get("text")
        obj=get_object_or_404(Recipe, pk=pk)
        us=request.user.profile
        com=Comment.objects.create(author=us, text=text, rate=rating, recipe=obj)
        return redirect(reverse("detail", kwargs={"pk":pk},))
    
class SignInPage(View):
    def get(self,request):
        return render(request=request, template_name="login.html")
    def post(self, request):
        username=request.POST.get("username")
        password=request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(reverse("main"))

        else:
            return render(request, 'login.html', context={"error":"Invalid username or password"})

class SignOutPage(View):
    def get(self, request):
        logout(request=request)
        return redirect(reverse("login"))

    
class SignUpPage(View):
    def get(self, request):
        return render(request=request, template_name="register.html")
    def post(self, request):
        username=(request.POST.get("username"))
        name=(request.POST.get("name"))
        password=(request.POST.get("password"))
        if User.objects.filter(username=username).exists():
            return render(request=request, template_name="register.html", context={"error":"This user is already exsit"})
        else:
            us=User.objects.create_user(username=username, password=password)
            Profile.objects.create(user=us, full_name=name)
            login(request, us)
            return redirect(reverse("main"))
    
    
class ProfilePage(View):
    def get(self, request):
        us=request.user.profile
        obj=Recipe.objects.filter(author=us).all()
        return render(request=request, template_name="profile.html", context={"user":us, "obj":obj})
        