from django.urls import path

from . import views

urlpatterns = [
    path("add/", views.student_create, name="student_create"),
    path("home/", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("list/", views.student_list, name="student_list"),
    path("<int:record_id>/edit/", views.student_update, name="student_update"),
    path("<int:record_id>/delete/", views.student_delete, name="student_delete"),
    path("<int:record_id>/", views.student_detail, name="student_detail"),
    path("teachers/", views.teacher_list, name="teacher_list"),
    path("teachers/add/", views.teacher_create, name="teacher_create"),
    path("teachers/<int:record_id>/edit/", views.teacher_update, name="teacher_update"),
    path("teachers/<int:record_id>/delete/", views.teacher_delete, name="teacher_delete"),
    path("teachers/<int:record_id>/", views.teacher_detail, name="teacher_detail"),
]
