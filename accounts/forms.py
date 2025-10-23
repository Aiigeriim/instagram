from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm


class MyUserCreationForm(UserCreationForm):

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ['username', 'email', 'avatar', 'password1', 'password2',
                  'first_name', 'description', 'phone', 'gender']

class MyUserChangeForm(UserChangeForm):

    class Meta(UserChangeForm.Meta):
        model = get_user_model()
        fields = ['username', 'email', 'avatar',
                  'first_name', 'description', 'phone', 'gender']



