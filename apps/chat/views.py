from django.http import HttpResponse

def chat_home(request):
    return HttpResponse("Chat app is working.")
