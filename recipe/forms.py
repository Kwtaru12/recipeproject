from django.forms import ModelForm
from .models import RecipePost

class RecipePostForm(ModelForm):
    class Meta:
        model = RecipePost
        fields =['category','ingredients','instructions','title','comment','image1','image2','cook_time','difficulty']