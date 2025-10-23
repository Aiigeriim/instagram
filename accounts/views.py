from django.contrib.auth import get_user_model, login
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models import Q
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse
from django.views.generic import CreateView, DetailView, ListView, UpdateView

from accounts.forms import MyUserCreationForm, MyUserChangeForm
from webapp.forms import SearchForm


class RegisterView(CreateView):
    template_name = "user_create.html"
    model = get_user_model()
    form_class = MyUserCreationForm


    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(reverse('accounts:profile', kwargs={'pk': user.pk}))


    # def get_success_url(self):
    #     return reverse("accounts:login")
        # next = self.request.GET.get('next')
        # if not next:
        #     next = self.request.POST.get('next')
        # if not next:
        #     next = reverse("webapp:project_list")
        # return next

class UpdateProfileView(PermissionRequiredMixin, UpdateView):
    template_name = "profile_update.html"
    form_class = MyUserChangeForm
    model = get_user_model()

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(reverse('accounts:profile', kwargs={'pk': user.pk}))

    def has_permission(self):
        return self.request.user.pk == self.get_object().pk


class ProfileView(LoginRequiredMixin, DetailView):
    template_name = 'profile.html'
    model = get_user_model()
    context_object_name = 'user_obj'


class FollowView(PermissionRequiredMixin, CreateView):

    def get(self, request, *args, **kwargs):
        user = get_object_or_404(get_user_model(), pk=self.kwargs.get('pk'))
        if request.user in user.followers.all():
            user.followers.remove(request.user)
        else:
            user.followers.add(request.user)
        return redirect('accounts:profile', pk=user.pk)

    def has_permission(self):
        user = get_object_or_404(get_user_model(), pk=self.kwargs.get('pk'))
        return self.request.user != user

class FollowersView(LoginRequiredMixin, ListView):
    model = get_user_model()
    template_name = 'followers.html'

    def get_queryset(self):
        return super().get_queryset()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_obj = get_object_or_404(get_user_model(), pk=self.kwargs.get('pk'))
        context['followers'] = user_obj.followers.all()
        return context


class FollowingView(LoginRequiredMixin, ListView):
    model = get_user_model()
    template_name = 'followings.html'

    def get_queryset(self):
        return super().get_queryset()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_obj = get_object_or_404(get_user_model(), pk=self.kwargs.get('pk'))
        context['followings'] = user_obj.following.all()
        return context

class UserListView(LoginRequiredMixin, ListView):
    model = get_user_model()
    template_name = 'users_list.html'
    context_object_name = 'users'


    # def get_queryset(self):
    #     return super().get_queryset()

    def dispatch(self, request, *args, **kwargs):
        self.form = self.get_search_form()
        self.search_value = self.get_search_value()
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.search_value:
            print(self.search_value)
            queryset = queryset.filter(Q(username__icontains=self.search_value) | Q(email__icontains=self.search_value) | Q(first_name__icontains=self.search_value))
        return queryset

    def get_search_form(self):
        return SearchForm(self.request.GET)

    def get_search_value(self):
        if self.form.is_valid():
            return self.form.cleaned_data['search']

