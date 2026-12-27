from django.urls import path

from apps.core import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tareas/demo/", views.enqueue_demo_task, name="enqueue_demo_task"),
]
