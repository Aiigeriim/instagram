from django.contrib.auth.models import AbstractUser, UserManager, User
from django.db import models
from django.urls import reverse

GENDER_CHOICES = [('Male', 'Мужской'), ('Female', 'Женский')]


class MyUser(AbstractUser):
    # REQUIRED_FIELDS = ['username','email', 'avatar', 'password1']

    avatar = models.ImageField(upload_to="avatars", verbose_name='Аватар')
    description = models.TextField(max_length=2000, verbose_name="Информация ", blank=True, null=True)
    phone = models.CharField(max_length=30, verbose_name="Номер телефона", blank=True, null=True)
    gender = models.CharField(choices=GENDER_CHOICES, verbose_name="Пол")
    followers = models.ManyToManyField("self", related_name='following', symmetrical=False)


    def __str__(self):
        return self.username

    class Meta:
        db_table = 'users'
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def get_absolute_url(self):
        return reverse("accounts:profile", kwargs={"pk": self.pk})


