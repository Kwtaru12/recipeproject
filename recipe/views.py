from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView, CreateView, DeleteView
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import RecipePost
from .forms import RecipePostForm

class IndexView(ListView):
    template_name = 'index.html'
    queryset=RecipePost.objects.order_by('-posted_at')
    paginate_by= 9

@method_decorator(login_required,name='dispatch')
class CreateRecipeView(CreateView):
    form_class=RecipePostForm
    template_name="create.html"
    success_url=reverse_lazy('recipe:post_done')
    def form_valid(self,form):
        postdata=form.save(commit=False)
        postdata.user=self.request.user
        postdata.save()
        return super().form_valid(form)

class PostSuccessView(TemplateView):
    template_name='post_success.html'

class CategoryView(ListView):
    template_name='index.html'
    paginate_by=9
    def get_queryset(self):
        category_id=self.kwargs['category']
        categories=RecipePost.objects.filter(category=category_id).order_by('-posted_at')
        return categories

class UserView(ListView):
    template_name='index.html'
    paginate_by=9
    def get_queryset(self):
        user_id=self.kwargs['user']
        user_list=RecipePost.objects.filter(user=user_id).order_by('-posted_at')
        return user_list

class RecipeDetailView(DetailView):
    template_name='recipe_detail.html'
    model=RecipePost

class MypageView(ListView):
    template_name='mypage.html'
    paginate_by=9
    def get_queryset(self):
        queryset=RecipePost.objects.filter(user=self.request.user).order_by('-posted_at')
        return queryset

class RecipeDeleteView(DeleteView):
    model=RecipePost
    template_name='recipe_delete.html'
    success_url=reverse_lazy('recipe:mypage')
    def delete(self,request,*args,**kwargs):
        return super().delete(request,*args,**kwargs)


