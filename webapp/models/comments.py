from django.contrib.auth import get_user_model
from django.db import models
from django.urls import reverse

from webapp.models import CreateUpdateModel


class Comment(CreateUpdateModel):
    comment = models.CharField(max_length=100, verbose_name="Комментарий")
    post = models.ForeignKey("webapp.Post", related_name="comments", on_delete=models.CASCADE, verbose_name="Публикация")
    author = models.ForeignKey(get_user_model(), related_name='comments', on_delete=models.SET_DEFAULT, default=1)

    def __str__(self):
        return self.comment

    class Meta:
        db_table = 'comments'
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def get_absolute_url(self):
        return reverse('webapp:post_view', kwargs={'pk': self.post_id})