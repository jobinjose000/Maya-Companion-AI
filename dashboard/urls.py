from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("new/", views.new_chat, name="new_chat"),
    path("<int:conversation_id>/", views.dashboard, name="conversation"),
    path("delete/<int:conversation_id>/",views.delete_chat,name="delete_chat",),
    path("send/",views.send_message,name="send_message",),
]