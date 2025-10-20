from django.http import HttpResponse

def index(request):
    return HttpResponse("Appointments app is working.")
