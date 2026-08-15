from django.urls import path
from .views import users_list,users_create,users_edit,users_delete,users_detail

urlpatterns = [
    path("users/",users_list,name="users_list"),
    path("users/<int:pk>/",users_detail,name="users_detail"),
    path("users/create/",users_create,name="users_create"),
    path("users/<int:pk>/edit/",users_edit,name="users_edit"),
    path("users/<int:pk>/delete/",users_delete,name="users_delete"),
]