from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.utils import timezone
from django.views import View
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView, ListView

from webapp.forms import PostForm
from webapp.models import Post

class PostList(ListView):
    template_name = 'posts/main-page.html'
    model = Post
    context_object_name = "posts"
    ordering = ("-created",)

    def get_queryset(self):
        return super().get_queryset()


class PostCreate(PermissionRequiredMixin, CreateView):
    form_class = PostForm
    template_name = 'posts/post-create.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

    def has_permission(self):
        user_obj = get_object_or_404(get_user_model(), id=self.kwargs.get('pk'))
        print(user_obj)
        return self.request.user.pk == user_obj.pk


class PostUpdate(PermissionRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'posts/post-update.html'

    def has_permission(self):
        return self.request.user == self.get_object().author

class PostDelete(PermissionRequiredMixin, DeleteView):
    model = Post
    template_name = 'posts/post-delete.html'

    def has_permission(self):
        return self.request.user == self.get_object().author

    def get_success_url(self):
        post = get_object_or_404(Post, pk=self.kwargs['pk'])
        return reverse("accounts:profile", kwargs={"pk": post.author.pk})


class PostDetail(LoginRequiredMixin, DetailView):
    template_name = 'posts/post-detail.html'

    def get_queryset(self):
        return Post.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["days_ago"] = timezone.now() - self.object.created
        return context


class PostLike(LoginRequiredMixin,View):

    def get(self, request, *args, **kwargs):
        post = get_object_or_404(Post, pk=self.kwargs['pk'])
        if request.user in post.like_users.all():
            post.like_users.remove(request.user)
        else:
            post.like_users.add(request.user)
        return HttpResponseRedirect(self.request.GET.get('next', reverse('webapp:post_view', kwargs={'pk': post.pk})))


