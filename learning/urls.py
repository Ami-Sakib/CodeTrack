
from django.urls import path
from . import views

urlpatterns = [
    path('', views.module_list, name='module_list'),
    path('module/<int:module_id>/', views.class_list, name='class_list'),
    path('class/<int:class_id>/', views.class_detail, name='class_detail'),

    path(
        'instructor/my-classes/',
        views.instructor_my_classes,
        name='instructor_my_classes'
    ),

    path(
        'instructor/create-class/',
        views.instructor_create_class,
        name='instructor_create_class'
    ),
]
