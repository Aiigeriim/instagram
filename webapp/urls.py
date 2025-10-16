from django.urls import path

from webapp.views import PostCreate, PostDetail, PostLike
from webapp.views.comments import CommentCreate

app_name = "webapp"

urlpatterns = [
    # path('', PostsListView.as_view(), name="posts_list"),
    path('posts/add/', PostCreate.as_view(), name="post_add"),
    path('post/<int:pk>/', PostDetail.as_view(), name="post_view"),
    # path('post/<int:pk>/update/', PostUpdateView.as_view(), name="post_update"),
    # path('post/<int:pk>/delete/', PostDeleteView.as_view(), name="post_delete"),
    path('post/<int:pk>/like/', PostLike.as_view(), name="post_like"),

    path('post/<int:pk>/comments/add/', CommentCreate.as_view(), name="comment_add"),
]