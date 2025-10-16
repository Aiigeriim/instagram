from webapp.forms import BaseForm
from webapp.models import Comment


class CommentForm(BaseForm):

    class Meta:
        model = Comment
        fields = ['comment']
