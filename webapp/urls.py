from django.urls import path

from webapp.views import PostCreate, PostDetail, PostLike, PostUpdate, PostDelete, PostList
from webapp.views import CommentCreate, CommentUpdate

app_name = "webapp"

urlpatterns = [
    path('posts/list/', PostList.as_view(), name="posts_list"),
    path('post/add/', PostCreate.as_view(), name="post_add"),
    path('post/<int:pk>/', PostDetail.as_view(), name="post_view"),
    path('post/<int:pk>/update/', PostUpdate.as_view(), name="post_update"),
    path('post/<int:pk>/delete/', PostDelete.as_view(), name="post_delete"),
    path('post/<int:pk>/like/', PostLike.as_view(), name="post_like"),

    path('post/<int:pk>/comments/add/', CommentCreate.as_view(), name="comment_add"),
    # path('post/<int:pk>/comments/<int:pk>/update/', CommentUpdate.as_view(), name="comment_update"),

]