from django.db import models


class CreateUpdateModel(models.Model):
    created = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated = models.DateTimeField(auto_now=True, verbose_name='<Дата обновления')

    class Meta:
        abstract = True