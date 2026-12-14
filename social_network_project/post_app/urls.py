from django.urls import path
from .views import *

urlpatterns = [
    path('', MainPageView.as_view(), name = 'main'),
    path('create/', CreatePostView.as_view(), name = "create_post"),
    path('userprofile/', UserPostView.as_view(), name = "user_post"),
    path('my_posts/', MyPostsView.as_view(), name = "my_posts")
]