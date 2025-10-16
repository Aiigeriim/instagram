from django.contrib.auth import get_user_model, login
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import CreateView, DetailView

from accounts.forms import MyUserCreationForm
from webapp.models import Post


class RegisterView(CreateView):
    template_name = "user_create.html"
    model = get_user_model()
    form_class = MyUserCreationForm


    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.get_success_url())

    def get_success_url(self):
        return reverse("accounts:profile")
        # next = self.request.GET.get('next')
        # if not next:
        #     next = self.request.POST.get('next')
        # if not next:
        #     next = reverse("webapp:project_list")
        # return next


class ProfileView(DetailView):
    template_name = 'profile.html'
    model = get_user_model()
    context_object_name = 'user_obj'

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context['posts'] = Post.objects.filter(author=self.request.user)
    #     return context



