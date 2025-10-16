from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from accounts.views import RegisterView, ProfileView

app_name = "accounts"

urlpatterns = [
    path("login/", LoginView.as_view(template_name='login.html'), name="login"),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('', RegisterView.as_view(), name='registration'),
    path('profile/<int:pk>', ProfileView.as_view(), name='profile'),

]