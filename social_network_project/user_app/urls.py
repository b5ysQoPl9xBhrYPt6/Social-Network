from django.urls import path
from .views.friends import *
from .views import *

urlpatterns = [
    path('auth/', AuthView.as_view(), name = 'auth'),
    path('send_reg/', RegistrationView.as_view(), name = 'send_reg'),
    path('send_verify_code/', VerifyCodeView.as_view(), name = 'send_verify_code'),
    path('send_login/', CustomLoginView.as_view(), name = 'send_login'),
    path('send_logout/', LogoutView.as_view(), name = 'send_logout'),
    path('friends/', FriendsView.as_view(), name = 'friends'),
    path('friends/action/', FriendActionView.as_view(), name = 'friend_action'),
    path('friends/get/', GetFriendSectionView.as_view(), name = 'friend_get'),
    path('send_first_login/', FirstLoginFormView.as_view(), name = 'send_first_login'),
    path('', RedirectView.as_view())
]