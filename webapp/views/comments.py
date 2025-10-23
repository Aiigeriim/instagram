from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, UpdateView

from webapp.forms.comments import CommentForm
from webapp.models import Post, Comment


class CommentCreate(LoginRequiredMixin, CreateView):
    form_class = CommentForm
    template_name = 'comments/create_comment.html'

    def form_valid(self, form):
        post = Post.objects.get(pk=self.kwargs['pk'])
        form.instance.post = post
        form.instance.author = self.request.user
        return super().form_valid(form)

class CommentUpdate(LoginRequiredMixin, UpdateView):
    model = Comment
    form_class = CommentForm
    template_name = 'comments/update_comment.html'

