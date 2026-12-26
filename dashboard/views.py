
from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def dashboard_home(request):

    user = request.user

    if user.is_superuser or user.is_staff:
        return render(request, 'dashboard/admin_dashboard.html')

    elif user.role == 'INSTRUCTOR':
        return render(request, 'dashboard/instructor_dashboard.html')

    else:
        return render(request, 'dashboard/student_dashboard.html')
