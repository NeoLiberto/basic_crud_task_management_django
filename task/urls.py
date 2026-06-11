from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),path("task/add_task", views.addTask, name="add_task"),
    path("task/task_list", views.TaskList, name='task_list'),
    path("task/task_update/<int:id>/", views.TaskUpdate, name='task_update'),
    path("task/task_delete/<int:id>/", views.TaskDelete, name='task_delete'),
    
    
    ]
