from django.utils import timezone
from django.views.generic import CreateView, DetailView

from webapp.forms import PostForm
from webapp.models import Post


class PostCreate(CreateView):
    form_class = PostForm
    template_name = 'post-create.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class PostDetail(DetailView):
    template_name = 'post-detail.html'

    def get_queryset(self):
        return Post.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["days_ago"] = timezone.now() - self.object.created
        return context
