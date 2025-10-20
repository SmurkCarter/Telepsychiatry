from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse

def dashboard_home(request):
    return HttpResponse("Dashboard app is working.")


@login_required
def clinician_dashboard(request):
    return render(request, "dashboard/clinician.html")

@login_required
def student_dashboard(request):
    return render(request, "dashboard/student.html")
