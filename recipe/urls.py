from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


app_name = 'recipe'  

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('create/', views.CreateRecipeView.as_view(), name='create'),
    path('create/done/', views.PostSuccessView.as_view(), name='post_done'),
    path('category/<int:category>/', views.CategoryView.as_view(), name='recipe_by_category'),
    path('user/<int:user>/', views.UserView.as_view(), name='recipe_by_users'),
    path('detail/<int:pk>/', views.RecipeDetailView.as_view(), name='recipe_detail'),
    path('mypage/', views.MypageView.as_view(), name='mypage'),
    path('delete/<int:pk>/', views.RecipeDeleteView.as_view(), name='recipe_delete'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)