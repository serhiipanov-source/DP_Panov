from django.http import HttpResponse

def home(request):
    return HttpResponse("Головна сторінка")

def resume(request):
    return HttpResponse("Резюме студента Panov")
