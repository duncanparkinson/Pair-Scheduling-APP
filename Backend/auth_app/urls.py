from django.urls import path

from .views.csrf import CsrfTokenView
from .views.loginlogout import LogoutView, UserView
from .views.test_login import TestLoginView
from .views.test_tag import TestTagView
from .views.test_user_tags import TestUserTagsView

urlpatterns = [
    path("user/", UserView.as_view(), name="user"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("csrf/", CsrfTokenView.as_view(), name="csrf-token"),
    path("test-login/", TestLoginView.as_view(), name="test-login"),
    path("test-tag/", TestTagView.as_view(), name="test-tag"),
    path("test-user-tags/", TestUserTagsView.as_view(), name="test-user-tags"),
]
