from django.contrib.auth import get_user_model
from django.db import models
from django.urls import reverse


class CreateUpdateModel(models.Model):
    created = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated = models.DateTimeField(auto_now=True, verbose_name='<Дата обновления')

    class Meta:
        abstract = True


class Post(CreateUpdateModel):
    image = models.ImageField(upload_to='posts', verbose_name='Фотография')
    caption = models.TextField(verbose_name='Описание', blank=True, null=True)
    author = models.ForeignKey(get_user_model(), on_delete=models.CASCADE,related_name="posts", verbose_name='Автор')
    like_users = models.ManyToManyField(get_user_model(), related_name='liked_posts', verbose_name='Лайки')

    def __str__(self):
        return f'{self.pk} - {self.author.username}'

    def get_absolute_url(self):
        return reverse('webapp:post_view', kwargs={'pk': self.pk})


    class Meta:
        db_table = 'posts'
        verbose_name = 'Публикация'
        verbose_name_plural = 'Публикации'
