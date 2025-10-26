from django.urls import path
from .views import MainPage,SignOutPage,  RecipePage, RecipeAddPage, RecipeDetailPage, SignInPage, SignUpPage, RecipeDeletePage, ProfilePage
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', MainPage.as_view(), name="main"),
    path('recipes/', RecipePage.as_view(), name="recipes"),
    path('recipes/<int:pk>/', RecipeDetailPage.as_view(), name="detail"),
    path('recipes/change/<int:pk>/', RecipeDetailPage.as_view(), name="edit"),
    path('recipes/delete/<int:pk>/', RecipeDeletePage.as_view(), name="delete"),
    path('recipes/add/', RecipeAddPage.as_view(), name="add"),
    path('sign-in/', SignInPage.as_view(), name="login"),
    path('sign-out/', SignOutPage.as_view(), name="logout"),
    path('sign-up/', SignUpPage.as_view(), name="register"),
    path('profile/', ProfilePage.as_view(), name="profile"),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)