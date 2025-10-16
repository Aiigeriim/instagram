

from webapp.forms import BaseForm
from webapp.models import Post


class PostForm(BaseForm):
    class Meta:
        model = Post
        fields = ['image', 'caption']