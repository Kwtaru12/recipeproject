from django.db import models
from accounts.models import CustomUser

class Category(models.Model):
    title=models.CharField(
        verbose_name='カテゴリ',
        max_length=20)

    def __str__(self):
        return self.title

class RecipePost(models.Model):
    user=models.ForeignKey(
        CustomUser,
        verbose_name='ユーザー',
        on_delete=models.CASCADE
        )
    category=models.ForeignKey(
        'recipe.Category',
        verbose_name='カテゴリ',
        on_delete=models.PROTECT
        )
    title=models.CharField(
        verbose_name='タイトル',
        max_length=200
        )
    ingredients = models.TextField(
        verbose_name='材料',
        help_text='自由に記入してください（例：玉ねぎ1個、卵2個 など）'
        )
    instructions = models.TextField(
        verbose_name='作り方',
        help_text='手順を詳しく記述してください'
        )
    comment=models.TextField(
        verbose_name='コメント',
        )
    image1=models.ImageField(
        verbose_name='イメージ１',
        upload_to='photos'
        )
    image2=models.ImageField(
        verbose_name='イメージ２',
        upload_to='photos',
        blank=True,
        null=True
        )
    cook_time = models.PositiveIntegerField(
        verbose_name='調理時間（分）',
        blank=True,
        null=True
        )
    difficulty = models.CharField(
        verbose_name='難易度',
        max_length=10,
        choices=[('EASY', 'かんたん'), ('NORMAL', 'ふつう'), ('HARD', 'むずかしい')],
        default='NORMAL'
        )
    posted_at=models.DateTimeField(
        verbose_name='投稿日時',
        auto_now_add=True
        )
    def __str__(self):
        return self.title