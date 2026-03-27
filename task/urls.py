from django.urls import path
from . import views

urlpatterns = [
    path('',views.task_list),
    path('addtask/',views.add_task,name='add_task')
]
