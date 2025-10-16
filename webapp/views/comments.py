from django.views import View
from django.views.generic import CreateView

from webapp.forms.comments import CommentForm
from webapp.models import Post


class CommentCreate(CreateView):
    form_class = CommentForm
    template_name = 'comments/create_comment.html'

    def form_valid(self, form):
        post = Post.objects.get(pk=self.kwargs['pk'])
        form.instance.post = post
        form.instance.author = self.request.user
        return super().form_valid(form)


