
from django.contrib import admin
from django.urls import path, include
from students import views

urlpatterns = [
    # Django Admin
    path('admin/', admin.site.urls),

    # Django Authentication
    path('accounts/', include('django.contrib.auth.urls')),

    # Existing API Endpoints
    path('', views.index, name='index'),
    path('health/', views.health_check, name='health-check'),
    path('students/<int:student_id>/', views.student_detail, name='student-detail'),

    # Protected Endpoint
    path('secure-data/', views.secure_data_view, name='secure-data'),
    path('staff-data/', views.staff_data_view, name='staff-data'),
    path(
    'student-records/',
    views.student_records_view,
    name='student-records'
),
]
