from django.urls import path
from .views import CreateProfileView, CreateProfileViewMain, ProfilesView

urlpatterns = [
    path("", CreateProfileView.as_view()),
    path("create", CreateProfileViewMain.as_view()),
    path("list", ProfilesView.as_view())
]
