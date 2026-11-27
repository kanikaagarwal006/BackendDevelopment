from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import permission_required

def index(request):
    return JsonResponse({
        "message": "Welcome to the Student Management API",
        "version": "1.0",
        "status": "running"
    })


# Health Check Endpoint
def health_check(request):
    return JsonResponse({
        "status": "ok"
    })


# Student Detail Endpoint
def student_detail(request, student_id):
    return JsonResponse({
        "student_id": student_id
    })


# Protected Student Data Endpoint
@login_required
def secure_data_view(request):
    return JsonResponse({
        "message": "You are authenticated.",
        "username": request.user.username
    })

# Staff-only endpoint
@staff_member_required
def staff_data_view(request):
    return JsonResponse({
        "message": "Staff access granted."
    })

# Permission-based Student Access
@permission_required(
    'students.view_student',
    raise_exception=True
)
def student_records_view(request):
    return JsonResponse({
        "message": "Student record access granted."
    })
