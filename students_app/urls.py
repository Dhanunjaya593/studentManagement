from django.urls import path 
from . import views 

urlpatterns = [
    path('',views.student_list,name='list'),
    path('add/',views.student_create, name = "add"),
    path("update/<int:id>/",views.student_update,name="update"),
    path("delete/<int:id>/",views.student_delete,name="delete")
]
