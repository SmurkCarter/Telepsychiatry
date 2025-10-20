from django.http import HttpResponse

def assessments_home(request):
    return HttpResponse("Assessments app is working.")
