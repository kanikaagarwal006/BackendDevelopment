
from django.urls import path
from students import views

urlpatterns = [
    path('', views.index, name='index'),
    path('health/', views.health_check, name='health-check'),
    path('students/<int:student_id>/', views.student_detail, name='student-detail'),
]
